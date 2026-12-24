# MetaTrader MCP server and API for MT4 and MT5

<!-- mcp-name: io.tickwire/metatrader -->

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT) [![MCP Registry](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fregistry.modelcontextprotocol.io%2Fv0.1%2Fservers%2Fio.tickwire%252Fmetatrader%2Fversions%2Flatest&query=%24.server.version&label=MCP%20Registry&logo=modelcontextprotocol)](https://registry.modelcontextprotocol.io/?q=io.tickwire%2Fmetatrader) [![MCP Server](https://img.shields.io/badge/MCP-Server-blue.svg)](https://tickwire.io/metatrader-mcp-server/) [![MetaTrader 4 & 5](https://img.shields.io/badge/MetaTrader-MT4%20%7C%20MT5-green.svg)](https://tickwire.io) [![Hosted API](https://img.shields.io/badge/Hosted-Cloud%20API-orange.svg)](https://tickwire.io)


Connect Claude, ChatGPT, Gemini, Codex, Cursor, VS Code or your own trading bot to a
**MetaTrader 4 or MetaTrader 5** account. [Tickwire](https://tickwire.io) runs a
real MetaTrader terminal for each account in the cloud and gives you one API
for both platforms: a hosted **MCP server**, a **REST API** and a **WebSocket**
stream. It works with any broker that offers MetaTrader, from Mac, Linux or
Windows. You don't need Windows, Wine or a VPS.

This repo holds the connection settings, two small quickstarts, and the
source of the optional local stdio MCP server in [`stdio/`](stdio/). The hosted
server itself is:

```
https://api.tickwire.io/mcp
```

- MCP page: https://tickwire.io/metatrader-mcp-server/
- Docs: https://tickwire.io/docs/
- OpenAPI: https://tickwire.io/openapi.json
- Free sandbox: https://tickwire.io/docs/sandbox/
- Pricing: https://tickwire.io/pricing/ (7-day free trial, then from $12 per account a month)

## Evidence and comparisons

- [MT5 API for AI trading agents](https://tickwire.io/ai-agents/): scoped OAuth or agent keys, idempotent execution, audit evidence and pre-trade controls.
- [How we built the MetaTrader API](https://dev.to/desmath3/how-we-built-a-metatrader-api-for-mt4-and-mt5-with-rest-websocket-mcp-and-ai-agents-fmd): DEV technical article covering REST, WebSocket, MCP, AI agents, idempotency, sandbox testing and dedicated static IPv4 egress.
- [MetaTrader pre-trade hook guide](https://tickwire.io/blog/write-a-pre-trade-hook/): signed allow, deny and hold decisions for AI trading agents, with FastAPI example code.
- [MT5 API idempotent order retry measurement](https://tickwire.io/blog/mt5-api-idempotent-order-retry-measurement/): measured public sandbox evidence for 30 same-key retries, one final position, conflict handling, honest unknown outcomes, a reproduction script, and machine-readable result JSON.
- [MetaTrader order execution API](https://tickwire.io/metatrader-order-execution-api/): MT4 and MT5 order placement, modification, closing and reconciliation, with the [idempotency and outcomes guide](https://tickwire.io/docs/idempotency/).
- [Dedicated IP for MetaTrader](https://tickwire.io/metatrader-dedicated-ip/): fixed static IPv4 egress for broker and prop-firm whitelists, with truthful reassignment and failover boundaries.
- [Copy trading API](https://tickwire.io/copy-trading-api/): build an authorised MT4 or MT5 copier with streaming, batch orders and audit evidence.
- [MT4 REST API](https://tickwire.io/mt4-api/) and [MT5 REST API](https://tickwire.io/mt5-api/): platform-specific order, position, history, streaming and deployment guides.
- [Provider comparisons](https://tickwire.io/compare/): sourced, factual comparisons with other hosted MetaTrader API approaches.

## Built with Tickwire

[Tickwire Mentor](https://mentor.tickwire.io) uses Tickwire's cloud MetaTrader connectivity for white-label MT4 and MT5 copy trading portals for trading mentors, academies, and signal communities. Public launch is scheduled for 5 January 2027. Its [free copy trading tools](https://mentor.tickwire.io/copy-trading-tools) are already public and require no signup or broker connection:

- [Copy trading lot size calculator](https://mentor.tickwire.io/copy-trading-position-sizing): compare fixed lot, multiplier, balance proportional, and risk percent sizing across three follower accounts.
- [Copy trading slippage calculator](https://mentor.tickwire.io/copy-trading-slippage-calculator): estimate latency drag, spread difference, follower cost, and gross edge.
- [Prop firm drawdown calculator](https://mentor.tickwire.io/prop-firm-drawdown-calculator): check daily, static, trailing, and end-of-day loss-rule room before copying trades.
- [Copy trading software cost guide](https://mentor.tickwire.io/copy-trading-software-cost): compare flat plans, per-account seats, setup fees, and revenue share.
- [Copy trading profit split calculator](https://mentor.tickwire.io/copy-trading-profit-split-calculator): model high-water mark performance fees, loss recovery, valuation conventions, and net ending capital.
- [Copy trading risk calculator](https://mentor.tickwire.io/copy-trading-risk-calculator): model one copied losing trade across follower accounts, pip values, equity impact, and daily or drawdown rule room.
- [Prop firm risk per trade calculator](https://mentor.tickwire.io/prop-firm-risk-per-trade-calculator): compare daily-room and losing-streak ceilings, convert them into broker-stepped units, and estimate streak probability.
- [Copy trading correlation calculator](https://mentor.tickwire.io/copy-trading-correlation-calculator): paste daily account results, measure pair correlation and shared loss days, and estimate effective independent accounts.
- [Prop firm copy trading rules compared](https://mentor.tickwire.io/prop-firm-copy-trading-rules-comparison): dated MT4 and MT5 evidence from 23 firm rulebooks.
- [Futures prop firm copy trading rules compared](https://mentor.tickwire.io/futures-prop-firm-copy-trading-rules): dated evidence across 48 futures firm rulebooks.

## Technical guides

- [MetaTrader algorithmic trading execution safety](docs/algorithmic-trading-execution-safety.md): truthful health, idempotency keys, unknown outcomes, pre-trade hooks, audit evidence, sandbox failure modes, and safe retries.
- [MetaTrader algorithmic trading API example in Python](docs/algorithmic-trading-bot-example.md): a runnable MT4 and MT5 moving-average sandbox bot with streaming, health checks, stable idempotency keys, and safe handling of unknown outcomes.
- [Build a MetaTrader trade copier architecture](docs/copy-trading-architecture.md): sizing, symbol conversion, netting and hedging, idempotency, failure states, risk controls, and audit evidence.
- [MetaTrader copy trading lot sizing formulas](docs/copy-trading-lot-sizing.md): fixed lot, multiplier, balance, equity, risk percent, contract conversion, broker limits, and worked examples.
- [MetaTrader copy trading slippage measurement](docs/copy-trading-slippage-measurement.md): signed entry and exit formulas, pip and monetary conversion, spread handling, latency sensitivity, distributions, edge cases, and evidence fields.
- [MetaTrader prop firm copy trading risk rules](docs/prop-firm-copy-trading-risk-rules.md): daily, static, trailing, and end-of-day loss floors, follower-room sizing, edge cases, evidence fields, and a pre-copy checklist.
- [Prop firm copy trading rules matrix](docs/prop-firm-copy-trading-rules-matrix.md): own-account copying boundaries, platform compatibility, product exceptions, external-direction limits, live Mentor references, machine-readable futures evidence, and a pre-copy checklist.
- [Copy trading profit split and high-water mark arithmetic](docs/copy-trading-profit-split-high-water-mark.md): gross-peak and net-equity conventions, loss recovery, no-high-water-mark comparison, evidence fields, and customer-facing term boundaries.
- [MetaTrader copy trading correlated risk](docs/copy-trading-correlated-risk.md): follower-first loss arithmetic, pip-value assumptions, daily and drawdown room, floor states, evidence fields, and execution boundaries.
- [Prop firm risk per trade and losing streak arithmetic](docs/prop-firm-risk-per-trade.md): rule-room ceilings, exact broker-step rounding, decimal boundaries, no-run recurrence, copy-trading constraints, and an operational checklist.
- [MetaTrader copy trading correlation arithmetic](docs/copy-trading-correlation.md): Pearson pair correlation, shared loss days, effective independent accounts, worked examples, execution boundaries, and an operational checklist.

## Glama MCP listing

Tickwire is listed on Glama as an ownership-verified hosted MCP connector:
[Tickwire for MetaTrader 4 and 5](https://glama.ai/mcp/connectors/io.tickwire/metatrader).
The installable stdio package also has a [Glama MCP server listing](https://glama.ai/mcp/servers/Desmath3/metatrader-mcp).
The listings show the live tools, health status, transport, and Glama's quality review, so users and AI-tooling directories can inspect the server before connecting.

## Public API directories

- [RapidAPI Hub listing](https://rapidapi.com/Desmath3/api/tickwire-metatrader-api): public endpoint catalog, free $0 Basic plan, sandbox quickstart, safety documentation and health status.
- [Postman API Network workspace](https://www.postman.com/desmath3-5514357/tickwire-metatrader-api/overview): public quickstart collection with keyless sandbox examples, placeholder credentials, OpenAPI links and safe AI-agent guidance.

## Portable agent skill

[`skills/tickwire-metatrader`](skills/tickwire-metatrader/) is the source of the portable OpenClaw and Agent Skills instruction pack. It teaches agents how to connect to the hosted MCP server or REST API, test in the sandbox, use scoped access, handle idempotency and treat unknown trade outcomes safely.

## OpenAI plugin package

The root `plugin.json` and `mcp.json` also form a portable OpenAI plugin package for the hosted MCP server. They declare OAuth dynamic client registration, the onboarding skill, listing metadata, review test cases and the public square icon. Build the minimal upload ZIP without repository development files:

```sh
python3 scripts/build_openai_plugin_zip.py dist/openai
```

The ZIP deliberately contains no credentials. Reviewer credentials, private sign-in instructions and the required walkthrough video belong in OpenAI's secure submission dashboard, not in this repository or package.

## Optional local stdio server

Most apps can connect directly to the hosted streamable HTTP endpoint above.
If an MCP client only runs local stdio servers, use the open-source
[`tickwire-mcp`](stdio/) Python package. It runs locally, forwards calls to
the Tickwire agent API with your scoped agent key, and exposes the same safety
model. Install it with `uvx tickwire-mcp stdio` or `pip install tickwire-mcp`.

A root [`Dockerfile`](Dockerfile) is also provided for clients and directories that
inspect or run the stdio server as a container:

```sh
docker build -t tickwire-mcp .
docker run --rm -i -e TICKWIRE_AGENT_KEY tickwire-mcp
```

The container runs as a non-root user and expects the scoped agent key in the
`TICKWIRE_AGENT_KEY` environment variable. Export it in your shell or provide it
through your secret manager rather than writing the key into the `docker run`
command line.

## Tools

What an AI agent can do depends on the sign-in scope you choose.

| Look | Trade (only with "Look and trade") |
| --- | --- |
| `list_accounts`, `get_agent_permissions`, `get_portfolio` | `place_order` |
| `get_account_health`, `get_account_info`, `get_account_snapshot` | `modify_position`, `close_position` |
| `get_positions`, `get_all_positions`, `get_orders` | `modify_order`, `cancel_order` |
| `get_quote`, `get_quotes`, `search_symbols`, `get_symbol_spec` | |
| `get_candles`, `get_history`, `get_history_stats` | |
| `get_trade_status`, `get_audit_log`, `search_tickwire_docs` | |

Every tool is marked read-only or not, so your AI app can ask you before it
changes anything.

How it keeps your account safe:

- **You choose.** When you sign in you pick the accounts and choose **Look
  only** or **Look and trade**. Start with Look only.
- **Never twice.** Every order carries an idempotency key. Sending the same
  call again returns the first answer and never places a second order.
- **Honest results.** Every trade answers `applied`, `rejected`, `held`,
  `no_change` or `unknown`. `unknown` means it may have executed: check
  positions before doing anything else. The agent is told never to retry it.
- **A reason on every trade.** Each trade records who sent it and why, in an
  audit log you can read.
- **Your rules.** Kill switches and your own pre-trade hook can stop or hold
  any order. Tickwire has no size or loss limits of its own: you set them.
- **Truthful health.** An account is `CONNECTED` only when its terminal says
  so, and stale prices are reported as stale.

## Connect

You need a Tickwire login. In every app below you can sign in with Tickwire
(OAuth: no key to copy), or send an agent key you made in the dashboard as
`Authorization: Bearer twag_...`. Use a demo account first.

### Claude (claude.ai and the Claude desktop app)

1. Open **Customize** > **Connectors**, press **+ Add**, then **Add custom connector**.
2. Name it Tickwire, paste `https://api.tickwire.io/mcp` and press **Continue**.
3. Keep the sign-in settings Claude suggests and press **Add**.
4. Sign in with Tickwire, pick the accounts, choose **Look only** or **Look and trade**, and press **Allow**.
5. In a chat, press **+** > **Connectors** and turn Tickwire on.

Team and Enterprise: an owner adds the connector under **Organization
settings** > **Connectors** first.

### Claude Code

```sh
claude mcp add --transport http tickwire https://api.tickwire.io/mcp
```

Then type `/mcp`, choose tickwire and sign in. With an agent key instead, see
[`mcp-config/claude-code.sh`](mcp-config/claude-code.sh).

### ChatGPT (Plus, Pro, Business, Enterprise, Education)

1. On chatgpt.com, open **Settings** > **Security and login** and turn on **Developer mode**.
2. Go to **Plugins** and press **+** to create an app.
3. Name it Tickwire, paste `https://api.tickwire.io/mcp` under **Connection**, choose **OAuth** and create it.
4. Sign in with Tickwire, pick the accounts, choose **Look only** or **Look and trade**, and press **Allow**.
5. In a new chat, open the **+** menu, choose **Developer mode** and select Tickwire.

These steps follow OpenAI's documentation.

### Gemini CLI

Gemini CLI supports remote MCP servers over Streamable HTTP. The fastest setup is the extension:

```bash
gemini extensions install https://github.com/Desmath3/metatrader-mcp
```

The extension uses the hosted server at `https://api.tickwire.io/mcp` and Gemini CLI's normal OAuth sign-in flow. For manual setup, put this in `~/.gemini/settings.json` and sign in when Gemini CLI asks:

```json
{
  "mcpServers": {
    "tickwire": {
      "httpUrl": "https://api.tickwire.io/mcp"
    }
  }
}
```

For a headless or repeatable setup, use a scoped read-only Tickwire agent key. Start with read tools only:

```json
{
  "mcpServers": {
    "tickwire": {
      "httpUrl": "https://api.tickwire.io/mcp",
      "headers": {
        "Authorization": "Bearer twag_your_agent_key"
      },
      "includeTools": [
        "list_accounts",
        "get_account_health",
        "get_account_info",
        "get_positions",
        "get_orders",
        "get_quote",
        "get_candles"
      ]
    }
  }
}
```

Google documents the current Gemini CLI MCP options in its [MCP server documentation](https://google-gemini.github.io/gemini-cli/docs/tools/mcp-server.html).

### OpenAI Codex

Codex CLI, the Codex IDE extension and the ChatGPT desktop MCP host can use the same remote MCP server. Put this in `~/.codex/config.toml`:

```toml
[mcp_servers.tickwire]
url = "https://api.tickwire.io/mcp"
bearer_token_env_var = "TW_AGENT_KEY_TICKWIRE"
enabled_tools = [
  "list_accounts",
  "get_agent_permissions",
  "get_account_health",
  "get_account_info",
  "get_positions",
  "get_orders",
  "get_quote",
  "get_candles",
]
default_tools_approval_mode = "prompt"
```

Then export a scoped read-only agent key in the shell that starts Codex:

```sh
export TW_AGENT_KEY_TICKWIRE='twag_your_agent_key'
```

The key value stays in the shell environment, not in the TOML file. Use OAuth instead when an interactive sign-in is easier. OpenAI documents the current Codex MCP configuration in the [Codex MCP documentation](https://developers.openai.com/codex/mcp/).

### Cursor

Put this in `~/.cursor/mcp.json` (or `.cursor/mcp.json` in a project), then
sign in when Cursor asks:

```json
{
  "mcpServers": {
    "tickwire": {
      "url": "https://api.tickwire.io/mcp"
    }
  }
}
```

With an agent key: [`mcp-config/cursor-agent-key.mcp.json`](mcp-config/cursor-agent-key.mcp.json).

### VS Code

Put this in `.vscode/mcp.json`, then start the server and sign in:

```json
{
  "servers": {
    "tickwire": {
      "type": "http",
      "url": "https://api.tickwire.io/mcp"
    }
  }
}
```

With an agent key (VS Code asks for it and stores it securely):
[`mcp-config/vscode-agent-key.mcp.json`](mcp-config/vscode-agent-key.mcp.json).

### Any other MCP client

Use the streamable HTTP address `https://api.tickwire.io/mcp`. The server
publishes its OAuth details at
`https://api.tickwire.io/.well-known/oauth-protected-resource`, with the scopes
`tickwire.read` and `tickwire.trade`. If your client can't sign in, send an
agent key as `Authorization: Bearer twag_...`.

### Clients that need a local stdio server

The hosted remote server is the simplest option. For MCP clients that only
start local stdio servers, use the published `tickwire-mcp` Python package:

```sh
uvx tickwire-mcp stdio
```

It needs a scoped agent key (`twag_...`) and the API address:

```json
{
  "mcpServers": {
    "tickwire": {
      "command": "uvx",
      "args": ["tickwire-mcp", "stdio"],
      "env": {
        "TICKWIRE_AGENT_KEY": "twag_...",
        "TICKWIRE_API_URL": "https://api.tickwire.io"
      }
    }
  }
}
```

Create the key in the Tickwire dashboard under AI agents, scoped to the
accounts the agent may use. Start read-only on a demo account. Python 3.11 or
newer is required. The package is a thin client of the same guarded Tickwire
agent API; it never talks to terminals directly.

## MCP tools

The hosted server exposes the same account, market, trading, and audit surface
to every MCP client. Create keys read-only first; `place_order`,
`modify_position`, `close_position`, `modify_order`, and `cancel_order` should
only be exposed when you deliberately want that agent to trade.

| Tool | What it does |
| --- | --- |
| `list_accounts` | Lists accounts this key may use: id, platform, server, login and status. |
| `get_agent_permissions` | Shows the read-only flag, kill switches, account scope and order-review hooks. |
| `get_portfolio` | Summarizes every accessible account, with totals by currency, health and open-position counts. |
| `get_account_health` | Reports `connected`, `disconnected` or `unknown`, with evidence. |
| `get_account_info` | Reads balance, equity, margin, free margin, leverage and currency. |
| `get_account_snapshot` | Reads account info, positions, orders, health and broker time together. |
| `get_positions` | Lists open positions on one account. |
| `get_all_positions` | Lists open positions across every account this key may use. |
| `get_orders` | Lists pending orders. |
| `get_quote` | Reads bid and ask for one symbol with their timestamps. |
| `get_quotes` | Reads bid and ask for up to 20 symbols in one call. |
| `search_symbols` | Finds broker symbol names by keyword or asset alias, such as gold, oil, EUR or US30. |
| `get_symbol_spec` | Reads volume limits, digits and contract size. |
| `get_candles` | Reads historical and live OHLCV candles for a symbol and timeframe. |
| `get_history` | Reads deals in a window: 24 hours by default, at most 31 days. |
| `get_history_stats` | Computes truthful closed-trade statistics, including net profit, win rate, volume and symbol breakdowns. |
| `place_order` | Places market, limit, stop and stop-limit orders with absolute stop loss and take profit. |
| `modify_position` | Changes a position's stop loss or take profit. |
| `close_position` | Closes a position in full or in part. |
| `modify_order` | Changes a pending order. |
| `cancel_order` | Cancels a pending order. |
| `get_trade_status` | Reads what happened to a trade by its idempotency key. |
| `get_audit_log` | Reads the agent's own audit trail. |
| `search_tickwire_docs` | Searches the public Tickwire docs and API reference. |

Order placement uses idempotency keys. If an outcome cannot be confirmed, the API says
`unknown` instead of pretending success, and the agent can inspect it with
`get_trade_status` before deciding what to do next.

## Example prompts for an AI trading agent

Read-only examples, safe for a `Look only` key on a demo account:

- "List my connected MT4 and MT5 accounts and warn me about any disconnected terminal."
- "Show my portfolio totals by currency and flag accounts with open positions."
- "Show open positions across all accounts, then group them by symbol."
- "Find the broker symbol for gold, read its specification, then show the current quote."
- "Read the latest 100 EURUSD M15 candles and summarize the recent range."
- "Compute closed-trade statistics for the last 24 hours without making any profit promises."
- "Check whether spread, stale quotes, or terminal health make trading unsafe right now."
- "Search the Tickwire docs for how broker server time is labelled."

Trading examples require a deliberate `Look and trade` key. Start on demo:

- "Buy 0.01 EURUSD on the demo account with the stop loss and take profit I provide. Use a fresh idempotency key and tell me the exact outcome."
- "Move the stop loss on position 123456 only after showing me the position first."
- "Close half of position 123456. If the outcome is unknown, inspect the trade status and positions before doing anything else."
- "Show every order your key sent today, with the actor, reason and final outcome."

A well-configured agent should ask before trading, never retry an `unknown` order
blindly, and use `get_trade_status`, positions and the audit log to verify what happened.

## Try the API in two minutes (free sandbox)

The sandbox gives you simulated MT4 and MT5 accounts that answer the real API.
No card, no broker login, no sign-in.

```sh
export TW=https://api.tickwire.io

# 1. A sandbox key and a connected MT5 account
curl -s -X POST "$TW/v1/sandbox/signup" -H "content-type: application/json" -d '{"platform": "mt5"}'

export TW_KEY=twsk_...   # apiKey from the answer, shown once
export ACC=acc_...       # account.id from the answer

# 2. Read the account
curl -s "$TW/users/current/accounts/$ACC/account-information" -H "auth-token: $TW_KEY"

# 3. Buy 0.01 EURUSD, with an idempotency key
curl -s -X POST "$TW/users/current/accounts/$ACC/trade" \
  -H "auth-token: $TW_KEY" -H "Idempotency-Key: first-order-1" \
  -H "X-Actor: quickstart" -H "X-Reason: trying Tickwire" \
  -H "content-type: application/json" \
  -d '{"actionType": "ORDER_TYPE_BUY", "symbol": "EURUSD", "volume": 0.01}'

# 4. See the position
curl -s "$TW/users/current/accounts/$ACC/positions" -H "auth-token: $TW_KEY"
```

The trade answers `"outcome": "applied"` with `numericCode` 10009. Send step 3
again with the same `Idempotency-Key` and you get the same answer and no second
position.

Want to see the hard cases? Sandbox logins simulate them: `1031` (reply lost,
but the order filled), `1032` (outcome unknown), `1019` (rejected, no money),
`1050` (frozen quotes) and `1040` (disconnect and reconnect). See
[magic logins](https://tickwire.io/docs/sandbox/#magic-logins).

### Python

[`python/quickstart.py`](python/quickstart.py) uses only the standard library:

```sh
python3 python/quickstart.py
```

For a fuller algorithmic trading example, [`examples/moving-average-bot/moving_average_bot.py`](examples/moving-average-bot/moving_average_bot.py) streams sandbox quotes, waits for synchronization, checks health, acts on a moving-average crossover, uses stable idempotency keys, and stops after an unknown outcome:

```sh
pip install -r examples/moving-average-bot/requirements.txt
python3 examples/moving-average-bot/moving_average_bot.py --platform mt5 --symbol EURUSD
```

See the [algorithmic trading API example guide](docs/algorithmic-trading-bot-example.md) before running it.

### TypeScript

[`typescript/quickstart.ts`](typescript/quickstart.ts) uses only the built-in
`fetch` (Node 18+):

```sh
npx tsx typescript/quickstart.ts
```

Both scripts get a sandbox, wait until the account reports `CONNECTED`, place
one order with its own idempotency key and reason, handle each outcome (and
never retry `unknown`), then close the position.

### Stream prices

```sh
websocat "wss://api.tickwire.io/users/current/accounts/$ACC/ws?auth-token=$TW_KEY"
{"type":"subscribe","marketData":[{"symbol":"EURUSD","subscriptions":[{"type":"quotes"}]}]}
```

## Moving to a broker account

Sign in at [tickwire.io](https://tickwire.io), connect a broker account (login,
password and server; demo or live, your choice), and swap the sandbox key and
account id for yours. The paths, fields and outcomes stay the same. Your broker
password is write-only: it is never returned or logged.

## Official MCP Registry metadata

[`server.json`](server.json) is the publication metadata for the official MCP
Registry. It declares the hosted streamable HTTP endpoint at
`https://api.tickwire.io/mcp`, the documentation site, and this repository as
the public configuration and quickstart source.

The hosted service uses OAuth. Clients should use the authorization flow rather
than a static API-key header where their MCP host supports it.

## FAQ

**Can ChatGPT, Claude, Gemini or Codex trade MT4 or MT5?** They can read account
and market data with a `Look only` key or OAuth grant. They can trade only when you
deliberately choose `Look and trade` and expose trading tools. Start on a demo account.

**Can I use MetaTrader on Mac without a VPS?** Yes. Tickwire runs the
MetaTrader terminal in its cloud. Your Mac, Linux machine, browser, or AI app talks to
Tickwire through MCP, REST or WebSocket.

**Do I need Windows?** No. The terminals run in Tickwire's cloud. Your code or
AI app can run anywhere.

**MT4 and MT5?** Both, through the same API. Where MT4 can't do something (market
depth, tick history), the API says `not_supported_on_mt4` instead of making up
data.

**Is the broker's time UTC?** Not always. The API labels broker time, and the
docs explain [time zones](https://tickwire.io/docs/time-zones/).

**Can an AI agent lose money?** Yes, if you let it trade. Start with Look only
on a demo account, add a pre-trade hook with your own limits, and read the
audit log.

## License

The code and settings in this repo are under the [MIT license](LICENSE). The
Tickwire service has its own [terms](https://tickwire.io/legal/terms/).
