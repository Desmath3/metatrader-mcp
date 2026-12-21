# MetaTrader algorithmic trading API example in Python

This repository includes a runnable MT4 and MT5 algorithmic trading example at [`examples/moving-average-bot/moving_average_bot.py`](../examples/moving-average-bot/moving_average_bot.py). It is an execution-engineering example, not a profitable strategy and not investment advice.

The bot demonstrates the parts a real automated strategy must get right:

1. Create or reuse a free simulated MT4 or MT5 sandbox account.
2. Wait for evidence-based account health before trading.
3. Stream quotes over the account WebSocket.
4. Wait until the stream is synchronized before trusting mirrored positions.
5. Evaluate a small moving-average crossover signal.
6. Check health again immediately before each order.
7. Send exactly one idempotency key for each trading decision.
8. Treat `unknown` as possibly executed and stop instead of retrying blindly.
9. Close the bot-opened sandbox position when the example exits.

The moving average is deliberately simple so the execution path stays easy to audit. Do not use it as a live trading strategy.

## Requirements

- Python 3.11 or newer
- The `tickwire` Python SDK
- No card, broker login, sign-in, Windows PC, VPS, or real money for the sandbox

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r examples/moving-average-bot/requirements.txt
```

## Run it on MT5

```sh
python3 examples/moving-average-bot/moving_average_bot.py --platform mt5 --symbol EURUSD
```

On the first run the script creates an anonymous sandbox and writes its credential to a private file under `~/.tickwire/`. The full key is never printed. Load it into this shell if you want to reuse the same simulated account:

```sh
set -a; . ~/.tickwire/moving-average-sandbox-<account-id>.env; set +a
```

On Linux and macOS the file is created with owner-only permissions. On Windows it stays in the user profile, whose normal access control is already user-scoped. Do not commit it or paste it into logs. On Windows, open the file and set the two variables in your shell rather than using the POSIX `set -a` command.

The default run waits up to 300 seconds and stops after the first crossover signal. Sandbox quotes move about once a second, but a crossover is market-dependent and is not guaranteed within that window.

## Run it on MT4

```sh
python3 examples/moving-average-bot/moving_average_bot.py --platform mt4 --symbol EURUSD
```

The same API shape is used for MT4 and MT5. Features that MT4 genuinely lacks, such as market depth, tick history, and stop-limit orders, are outside this example.

## Useful options

```sh
python3 examples/moving-average-bot/moving_average_bot.py \
  --fast 5 \
  --slow 20 \
  --volume 0.01 \
  --max-signals 1 \
  --max-runtime-seconds 300
```

- `--fast` and `--slow` control the moving-average windows in streamed quotes.
- `--volume` is the order volume. Keep it small while testing.
- `--max-signals` limits how many crossover decisions the example acts on.
- `--max-runtime-seconds` bounds the test.
- `--no-close-on-exit` leaves a bot-opened sandbox position open for inspection.

## What a successful run shows

A normal first signal looks like this shape:

```text
Connected sandbox acc_.... Streaming EURUSD on mt5.
Signal 1: buy 0.01 EURUSD; outcome=applied numericCode=10009 key=ma-open-acc_...-EURUSD-session-42
Close 123456: outcome=applied numericCode=10009
Finished after 1 signal(s).
```

The exact account, position, sequence, and broker values vary. The important part is the explicit `outcome` and stable idempotency key.

## Safety behavior to copy into your own bot

### Health is evidence, not process uptime

The bot waits for `/health` to report `healthy` and checks it again before each signal. If quotes become stale or the broker link drops, new orders are skipped.

### One decision gets one idempotency key

The opening key is derived from the account, symbol, stream session, and stream sequence:

```text
ma-open-{account_id}-{symbol}-{stream_session}-{stream_sequence}
```

A replayed decision within the same stream session reuses the same key, while a new stream session cannot collide with an old key just because its sequence numbers restart. A production bot should also persist its decision journal before sending, so a process crash cannot lose the key.

### `unknown` stops the automation

If the answer is `unknown`, the order may have executed. The example reads positions for evidence and stops. It never creates a new idempotency key and retries blindly.

### Shutdown waits for in-flight decisions

The example waits for an in-flight trading decision before closing the stream. It then closes the bot-opened sandbox position unless `--no-close-on-exit` was set or the close outcome was not confirmed. A close whose outcome is unknown is not retried blindly either.

### The example refuses to manage positions it did not open

If the reused sandbox already has a position in the same symbol, the example skips the signal rather than closing or reversing a position it does not own.

### Sandbox first

The example accepts only `twsk_` sandbox keys. Test failure modes with the sandbox magic logins before connecting any broker account. Login `1032` exercises an unknown order outcome, `1050` exercises frozen quotes, and `1040` exercises disconnect and reconnect behavior.

## Where to go next

- [MetaTrader algorithmic trading execution safety](algorithmic-trading-execution-safety.md): the full execution-safety guide.
- [`python/quickstart.py`](../python/quickstart.py): a zero-dependency single-order sandbox quickstart.
- [`typescript/quickstart.ts`](../typescript/quickstart.ts): the Node.js equivalent.
- [Tickwire trading bot guide](https://tickwire.io/docs/guides/trading-bot/): production bot architecture.
- [Tickwire Python SDK](https://tickwire.io/docs/sdk-python/): typed sync and async clients, resumable streaming, safe retries, and webhook verification.
