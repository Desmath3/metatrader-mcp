# MetaTrader algorithmic trading execution safety

Automated strategies and AI trading agents usually fail at execution boundaries rather than signal generation. A strategy that behaves cleanly in a backtest can double-open positions, trade on frozen prices, or lose track of orders when a broker link drops or a worker restarts.

This guide documents the execution-safety controls required when building an MT4 or MT5 trading bot, webhook executor, or agent against a hosted MetaTrader API. It is technical engineering documentation, not financial advice.

## Truthful health before trading

A running MetaTrader process is not automatically a working trading account. A terminal can remain up while logged out, blocked on a broker error, or connected to a broker whose price feed has stopped.

Treat health as a combination of three independent signals rather than a binary process check:

1. **Broker link:** the connection state the terminal reports.
2. **Recent account reads:** proof that the broker is actively answering account queries, not merely holding an open socket.
3. **Price movement:** whether Market Watch symbols are actually ticking (`prices_live`).

Tickwire exposes these signals on `GET /users/current/accounts/{account_id}/health` (see [Health](https://tickwire.io/docs/health/)):

| Status | HTTP | Meaning | Safe bot behavior |
| --- | --- | --- | --- |
| `healthy` | `200` | Connected, readable, and prices are moving (`prices_live` is `true`, or `null` right after startup) | Normal operation |
| `degraded` | `200` | Connected and readable, but no Market Watch price moved for 30 s (`reason_codes` includes `prices_stale`) | Pause new market orders; reads still work |
| `disconnected` | `503` | Terminal up, but no broker link, no account read in 60 s, or still reconciling after a restart (`reconciling: true`) | Pause trading; wait for `healthy` |
| `down` | `503` | Terminal unreadable or account not running (`reason_code` explains why) | Pause trading and alert |

Two details matter in automated monitors:

- **Read `status`, not just the HTTP code.** Both `healthy` and `degraded` return HTTP `200`. Also check `trading_enabled`, which is `true` only when the account is connected, is not an investor login, and has terminal trading enabled.
- **Refuse market orders on stale quotes.** When prices have stopped moving (`prices_live: false`), a symbol has been quiet for 5 minutes, or the broker serves a cached quote days old, Tickwire refuses new market orders with HTTP `409` (`quote_stale`, `sent: false`) and frees the idempotency key. Using `409` instead of `503` prevents generic HTTP retry middleware from automatically filling the order minutes later at an unintended price.

## Idempotency keys

Networks drop, containers restart, and webhook deliveries repeat. Every order placement, modification, or close must be safe to send more than once without placing a second trade.

On Tickwire, every mutating call accepts an `Idempotency-Key` header (1 to 255 printable ASCII characters; on `/users/current/.../trade`, `clientId` in the body also acts as the key when the header is omitted). See [Idempotency and trade outcomes](https://tickwire.io/docs/idempotency/).

```http
POST /users/current/accounts/acc_7Qx/trade
Idempotency-Key: sig-4411-acc_7Qx
X-Actor: momentum-bot
X-Reason: signal 4411 entry on EURUSD
```

Expected server behavior for an idempotent execution gateway:

- **Same key, same body:** returns the stored result with `Idempotent-Replayed: true` and sends nothing to the broker again.
- **Same key, different body:** returns `409 idempotency_conflict` so accidental key reuse fails loudly.
- **Duplicate while first call is still running:** returns `409 idempotency_in_flight` with `Retry-After` and does not send a second order.
- **Deterministic key derivation:** build the key from your own strategy decision ID and account ID so a crashed worker that restarts generates the exact same key.

Stored results are kept for 24 hours on `/v1` and account-management routes (up to 10,000 stored results per credential). In the open-source [`tickwire-mcp`](../stdio/tickwire_mcp/idempotency.py) stdio package, callers that pass `client_request_id` get a stable `c-<id>` key; otherwise the server derives a `d-...` key over a 60-second window from the normalized tool arguments while omitting the free-text reason.

## Unknown outcomes and restart reconciliation

In MetaTrader, `POST /trade` can return HTTP `200` even when the broker rejects an order. Inspect both the broker return code (`numericCode`, `stringCode`) and the normalized `outcome`:

| Outcome | Meaning | Required action |
| --- | --- | --- |
| `applied` | Confirmed by the broker or verified in terminal state | Record fill and continue |
| `no_change` | Requested state already matched (for example, closing an already-closed position) | Treat as complete |
| `partial` | Part of the requested volume filled | Record filled volume and remaining exposure |
| `rejected` | Broker or guard refused the request (`sent: false` confirms nothing left Tickwire) | Read error code; fix root cause before retrying |
| `held` | Your pre-trade hook held the order for human approval | Wait and check status later; do not resend |
| `unknown` | Reply was lost after the request may have reached the broker | Stop retrying; inspect broker state first |

Ambiguous broker failures happen when the link drops after an order leaves the terminal: MT5 codes such as `10031` (`TRADE_RETCODE_CONNECTION`), `10011`, `10012`, `10028`, and `10039`, and MT4 codes such as `128` (trade timeout), `6` (no connection), `139`, `142`, `143`, `1`, and `2`. When Tickwire cannot confirm the result by inspecting positions, orders, and deals, it returns `unknown` instead of guessing `applied`.

The same discipline applies across terminal restarts:

1. Each terminal connection writes the idempotency key to disk before sending an order. If the process crashes before recording the broker reply, the key remains `unknown` on restart and is never resent or freed for 24 hours.
2. After any restart, `/health` reports `status: "disconnected"` and `reconciling: true` until positions and orders are read again.
3. `restart_recovery.unknown_outcomes` on `/health` and `/snapshot` lists open `unknown` keys (both `source: "restart"` and `source: "while_running"`) alongside any `matching_positions` and `matching_orders` as evidence to verify, not automatic proof.

**Never retry an `unknown` outcome with a new idempotency key.** That is the fastest way to open duplicate positions. Inspect `GET /v1/agent/requests/{idempotency_key}` (or MCP `get_trade_status`), then read `/snapshot`, positions, orders, and deals and match on `clientId` before deciding whether a new order is needed.

## Pre-trade hooks and kill switches

Keep execution connectivity separate from risk policy. Prompt instructions or strategy-level comments are soft constraints; hard limits belong in deterministic code that runs outside the strategy or model before any order reaches the broker.

On Tickwire's guarded agent path, every order passes a fixed sequence before execution (see [Build an AI trading agent](https://tickwire.io/docs/guides/ai-agent/) and the [Pre-trade hooks API reference](https://tickwire.io/docs/reference/pretrade/)):

1. **Account scope:** verifies the agent key (`twag_...`) is allowed to access the target account.
2. **Read-only guard:** read-only keys stop with `403 read_only_key`.
3. **Kill switches:** per-agent-key and per-account switches stop execution with `kill_switch_engaged`.
4. **Pre-trade hook:** if configured, Tickwire sends a signed HTTPS `POST` to your service before forwarding the order.
5. **Single idempotent execution:** only allowed orders proceed to the terminal.

Your pre-trade hook receives:

- Headers: `X-Tickwire-Event: pretrade.decision_request`, `X-Tickwire-Hook-Id`, `X-Tickwire-Timestamp`, and `X-Tickwire-Signature` (`sha256=` HMAC-SHA256).
- Body: `request_id`, `deadline_ms` (default 2,000 ms), `account_id`, `platform`, `actor`, `reason`, the exact `order`, the target `position` (if applicable), and a fresh terminal `account` snapshot (`balance`, `equity`, `margin`, `free_margin`, `open_positions`) or `null` with `account_error` if the terminal could not answer in time.

Your hook returns a signed JSON response echoing `request_id` with `decision` set to `allow`, `deny`, or `hold`. The path fails closed: if your hook is unreachable, times out, or returns an invalid signature, the order is not sent. Tickwire does not impose its own position-size or daily-loss limits; rules such as max lot size, symbol allowlists, trading windows, and daily loss caps belong in your hook (see [Write a pre-trade hook for an AI trading agent](https://tickwire.io/blog/write-a-pre-trade-hook/)).

## Audit evidence and request logs

When a live trade behaves unexpectedly, you need a complete record of what was requested, why it was requested, and what the broker returned.

- **Actor and reason on every mutation:** send `X-Actor` and `X-Reason` (printable ASCII, or UTF-8 percent-encoded) on every trading call. Invalid control characters or non-ASCII bytes fail closed with `400 invalid_audit_header` and `sent: false`.
- **Account audit trail:** `GET /users/current/accounts/{account_id}/audit` returns terminal audit entries with timestamp, actor, reason, route, idempotency key, and outcome (see [Health, uptime, snapshot and audit trail](https://tickwire.io/docs/reference/account-health-audit/)).
- **End-to-end request IDs:** send your own `X-Request-ID` (1 to 128 characters from `A-Z`, `a-z`, `0-9`, `.`, `_`, `:`, `-`) or record the server-generated `X-Request-ID` returned on every response and error envelope (`error`, `code`, `message`, `requestId`, `docUrl`).
- **Request logs:** `GET /v1/request-logs` keeps 14 days of authenticated API calls with route, HTTP status, `errorCode`, `latencyMs`, `keyId`, and `accountId`. Failed calls (`4xx`/`5xx`) keep redacted request and response excerpts (up to 2 KiB each, with credential fields replaced by `[REDACTED]`), while successful calls never store bodies (see [Request logs](https://tickwire.io/docs/request-logs/)).

## Sandbox testing for failure modes

Do not wait for a live broker outage to test your retry and reconciliation code. Tickwire's [free sandbox](https://tickwire.io/docs/sandbox/) provides simulated MT4 and MT5 terminals via `POST /v1/sandbox/signup` with no card or broker login. Sandbox keys (`twsk_...`) are isolated from live accounts and every sandbox response carries `X-Tickwire-Sandbox: true`.

Add accounts on server `Tickwire-Sandbox` with magic logins to exercise specific failure paths deterministically on both `mt4` and `mt5`:

| Sandbox login | Simulated condition | What your bot should verify |
| --- | --- | --- |
| `1000` | Normal account (`EURUSD`, `GBPUSD`, `USDJPY`, `XAUUSD`) | `outcome: "applied"`, `numericCode: 10009`; replaying `Idempotency-Key` opens no second position |
| `1031` | Lost broker reply, order actually filled | Resolves to `outcome: "applied"`, `numericCode: 10009`; no retry needed |
| `1032` | Lost broker reply, no fill found | Resolves to `outcome: "unknown"`, `numericCode: -11`; bot inspects positions instead of resending |
| `1019` | Insufficient funds | `outcome: "rejected"`, `numericCode: 10019`; no blind retry |
| `1006` | Request rejected by broker | `outcome: "rejected"`, `numericCode: 10006`; error logged with `requestId` |
| `1040` | Drops for 30 s every 90 s | Reads return `503`, trades return `-10`, `/health` transitions `disconnected` → `healthy` |
| `1050` | Frozen quotes (closed market) | After 30 s `/health` is `degraded` (`prices_stale`); market orders fail `409 quote_stale` (`sent: false`) |
| `1060` / `1061` | OTP required / bad credentials | `DEPLOY_FAILED` and `/health` `down` (`ERR_OTP_REQUIRED` / `E_AUTH`) |
| `1080` | Slow fills (3 s delay) | Client timeouts and `409 idempotency_in_flight` handling work without duplicate orders |

## Safe retry rules

Treat read requests and trading mutations differently. A retry policy that works for `GET /positions` can duplicate positions on `POST /trade` (see [Errors](https://tickwire.io/docs/errors/) and [Build a trading bot](https://tickwire.io/docs/guides/trading-bot/)).

| Condition | Reads (`GET`) | Mutations (`POST /trade`, modifies, closes) |
| --- | --- | --- |
| `400`, `401`, `403`, `404` | Do not retry | Do not retry; fix request or credentials |
| `409 idempotency_conflict` | Not applicable | Do not retry; key was reused with a different body |
| `409 idempotency_in_flight` | Not applicable | Wait for `Retry-After` and replay with the **same** key |
| `409 quote_stale` (`sent: false`) | Not applicable | Wait until `/health` reports `prices_live: true`, then retry with the **same** key |
| `429` rate limited | Retry after `Retry-After` | Retry after `Retry-After` with the **same** key |
| `503 idempotency_unavailable` (`sent: false`) | Not applicable | Safe to retry with the **same** key |
| `503 not_connected` | Retry with backoff | Check `/health`; retry with the **same** key once `healthy` |
| `502` or transport timeout | Retry with backoff | Never generate a new key; replay with the **same** key or inspect state if `unknown` |
| `outcome: "unknown"` | Not applicable | **Never retry blindly**; read positions, orders, deals, and `get_trade_status` first |
| MT4 `146` (`numericCode: 10024`, trade context busy) | Not applicable | Decided before send; safe to retry with the **same** key |

## Public SDKs and runnable examples

Use these public examples and SDKs as starting points before connecting a real broker account:

- [`python/quickstart.py`](../python/quickstart.py): zero-dependency Python sandbox quickstart that waits for `CONNECTED`, sends an order with `Idempotency-Key`, `X-Actor`, and `X-Reason`, branches on `unknown` without retrying, and closes the position.
- [`examples/moving-average-bot/moving_average_bot.py`](../examples/moving-average-bot/moving_average_bot.py): runnable MT4 and MT5 algorithmic trading example using the Python SDK, synchronized quote streaming, evidence-based health checks, stable idempotency keys, and explicit `unknown` handling. Its walkthrough is in [`docs/algorithmic-trading-bot-example.md`](algorithmic-trading-bot-example.md).
- [`typescript/quickstart.ts`](../typescript/quickstart.ts): zero-dependency Node 18+ TypeScript sandbox quickstart implementing the same safety checks with built-in `fetch`.
- [`stdio/tickwire_mcp/idempotency.py`](../stdio/tickwire_mcp/idempotency.py): reference implementation of client-supplied and sliding-window derived idempotency keys in `tickwire-mcp`.
- [Tickwire Python SDK](https://tickwire.io/docs/sdk-python/) (`pip install tickwire`): typed sync and async clients with automatic `Idempotency-Key`, `X-Actor`, and `X-Reason` headers, safe read/mutation retry budgets, `OutcomeUnknown` exceptions on lost replies, resumable WebSocket streams, and HMAC webhook verification.
- [Tickwire documentation](https://tickwire.io/docs/) and [Quickstart](https://tickwire.io/docs/quickstart/): full REST, WebSocket, MCP, and sandbox reference.
