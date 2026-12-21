"""Educational MT4/MT5 moving-average crossover bot for the Tickwire sandbox.

This example is intentionally small enough to audit. It streams quotes, waits for
a synchronized mirror, checks account health before each decision, gives every
trading decision a stable idempotency key, and stops instead of retrying when an
outcome is unknown.

It is not investment advice and it is not a profitable strategy. Use it to test
execution behavior on a simulated account before writing your own strategy.

Install and run with Python 3.11 or newer:

    pip install tickwire
    python3 examples/moving-average-bot/moving_average_bot.py

By default the script creates a free anonymous MT5 sandbox account and writes
its credential to a private file under `~/.tickwire/`. The credential is never
printed. To reuse it, export `TICKWIRE_SANDBOX_KEY` and `TICKWIRE_ACCOUNT_ID`
from that file in your shell.

Docs: https://tickwire.io/docs/sandbox/
"""

from __future__ import annotations

import argparse
import asyncio
import os
import shlex
import stat
import sys
import time
from collections import deque
from pathlib import Path
from typing import Any

from tickwire import AsyncTickwire, sandbox_signup
from tickwire.errors import OutcomeUnknown

API = os.environ.get("TICKWIRE_API_URL", "https://api.tickwire.io").rstrip("/")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--platform", choices=("mt4", "mt5"), default="mt5")
    parser.add_argument("--symbol", default="EURUSD")
    parser.add_argument("--volume", type=float, default=0.01)
    parser.add_argument("--fast", type=int, default=5, help="fast moving-average length in quotes")
    parser.add_argument("--slow", type=int, default=20, help="slow moving-average length in quotes")
    parser.add_argument("--max-signals", type=int, default=1, help="stop after this many executed or rejected signals")
    parser.add_argument("--max-runtime-seconds", type=float, default=300.0)
    parser.add_argument("--no-close-on-exit", action="store_true", help="leave a bot-opened sandbox position open")
    args = parser.parse_args()
    if args.fast < 2 or args.slow <= args.fast:
        parser.error("--slow must be greater than --fast, and --fast must be at least 2")
    if args.volume <= 0:
        parser.error("--volume must be positive")
    return args


def write_sandbox_env(key: str, account_id: str) -> Path:
    """Store a new sandbox credential without printing it."""
    directory = Path.home() / ".tickwire"
    if os.name == "posix":
        if directory.is_symlink():
            raise RuntimeError(f"refusing to write a credential through symlinked directory {directory}")
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        directory_stat = directory.stat()
        if directory_stat.st_uid != os.getuid():
            raise RuntimeError(f"refusing to write a credential in {directory} because it is not owned by this user")
        if stat.S_IMODE(directory_stat.st_mode) != 0o700:
            directory.chmod(0o700)
    else:
        directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"moving-average-sandbox-{account_id}.env"
    content = (
        "# Private Tickwire sandbox credential for the moving-average example.\n"
        f"TICKWIRE_SANDBOX_KEY={shlex.quote(key)}\n"
        f"TICKWIRE_ACCOUNT_ID={shlex.quote(account_id)}\n"
    )
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC | getattr(os, "O_NOFOLLOW", 0), 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as handle:
        handle.write(content)
    if os.name == "posix":
        path.chmod(0o600)
    return path


def sandbox_credentials(platform: str) -> tuple[str, str]:
    """Return a sandbox key and account id, creating an anonymous sandbox if needed."""
    key = os.environ.get("TICKWIRE_SANDBOX_KEY")
    account_id = os.environ.get("TICKWIRE_ACCOUNT_ID")
    if key or account_id:
        if not key or not account_id:
            sys.exit("Set both TICKWIRE_SANDBOX_KEY and TICKWIRE_ACCOUNT_ID, or neither.")
        if not key.startswith("twsk_"):
            sys.exit("This example is sandbox-only. TICKWIRE_SANDBOX_KEY must start with twsk_.")
        return key, account_id

    created = sandbox_signup(API, platform=platform)
    key = created["apiKey"]
    account_id = created["account"]["id"]
    path = write_sandbox_env(key, account_id)
    print(f"Created a free sandbox account. Its private credential file is {path}.")
    if os.name != "posix":
        print("Reuse it by setting TICKWIRE_SANDBOX_KEY and TICKWIRE_ACCOUNT_ID from that file in your shell.")
    else:
        print("Reuse it in this shell with:")
        print(f"  set -a; . {shlex.quote(str(path))}; set +a")
    return key, account_id


async def wait_until_healthy(acc: Any, timeout_s: float = 120.0) -> None:
    """Wait for evidence-based health. Never treat process startup as proof."""
    deadline = time.monotonic() + timeout_s
    last = "unknown"
    while time.monotonic() < deadline:
        health = await acc.health()
        last = health.get("status", "unknown")
        if last == "healthy" and health.get("trading_enabled", True):
            return
        await asyncio.sleep(2)
    raise RuntimeError(f"account did not become healthy in time; last status was {last}")


def average(values: deque[float]) -> float:
    return sum(values) / len(values)


def position_side(position: dict[str, Any]) -> str | None:
    raw = str(position.get("type") or position.get("side") or "").lower()
    if "buy" in raw or "long" in raw:
        return "buy"
    if "sell" in raw or "short" in raw:
        return "sell"
    return None


def completed(result: dict[str, Any]) -> bool:
    return result.get("outcome") in {"applied", "partial", "no_change"}


def key_part(value: Any, max_length: int = 80) -> str:
    """Keep an idempotency-key part printable, bounded and portable."""
    return "".join(
        ch if ("a" <= ch <= "z" or "A" <= ch <= "Z" or "0" <= ch <= "9" or ch in "-_") else "-"
        for ch in str(value)
    )[:max_length]


async def position_count_for_report(acc: Any) -> str:
    try:
        return str(len(await acc.positions()))
    except Exception as exc:
        return f"unreadable ({type(exc).__name__})"


async def run_bot(args: argparse.Namespace) -> int:
    key, account_id = sandbox_credentials(args.platform)
    fast: deque[float] = deque(maxlen=args.fast)
    slow: deque[float] = deque(maxlen=args.slow)
    previous_diff: float | None = None
    signal_count = 0
    decision_count = 0
    stop = asyncio.Event()
    busy = asyncio.Lock()
    bot_position_id: str | None = None
    close_failed = False
    stream_session_id: str | None = None
    process_tag = key_part(f"process-{os.getpid()}-{int(time.time())}")

    async with AsyncTickwire(API, key, actor="ma-example") as tw:
        acc = tw.account(account_id)
        await wait_until_healthy(acc)
        print(f"Connected sandbox {account_id}. Streaming {args.symbol} on {args.platform}.")

        def note_stream_session(frame: dict[str, Any], _state: Any) -> None:
            nonlocal stream_session_id
            session = frame.get("sessionId")
            if not isinstance(session, str) and isinstance(frame.get("data"), dict):
                session = frame["data"].get("sessionId")
            if isinstance(session, str) and session:
                stream_session_id = key_part(session)

        def mutation_key(kind: str, seq: int | None) -> str:
            nonlocal decision_count
            decision_count += 1
            session = stream_session_id or process_tag
            sequence = seq if isinstance(seq, int) else f"decision-{decision_count}"
            return key_part(f"ma-{kind}-{account_id}-{args.symbol}-{session}-{sequence}", 220)

        async def close_bot_position(seq: int | None, why: str) -> bool:
            nonlocal bot_position_id, close_failed
            if not bot_position_id:
                return True
            close_key = mutation_key("close", seq)
            try:
                result = await acc.close_position(
                    bot_position_id,
                    idempotency_key=close_key,
                    reason=why,
                )
            except OutcomeUnknown as exc:
                close_failed = True
                count = await position_count_for_report(acc)
                print(
                    f"Close outcome is unknown for key {close_key}. Inspect {count} positions "
                    "before any retry. Stopping."
                )
                stop.set()
                return False
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                close_failed = True
                print(f"Close call failed before a confirmed outcome ({type(exc).__name__}). Inspect the account. Stopping.")
                stop.set()
                return False

            outcome = result.get("outcome")
            print(f"Close {bot_position_id}: outcome={outcome} numericCode={result.get('numericCode')}")
            if completed(result):
                bot_position_id = None
                return True
            close_failed = True
            if outcome == "unknown":
                count = await position_count_for_report(acc)
                print(f"Close outcome is unknown. Inspect {count} positions before any retry. Stopping.")
            else:
                print("Close was not confirmed. Inspect the account before any retry. Stopping.")
            stop.set()
            return False

        async def on_prices(frame: dict[str, Any], state: Any) -> None:
            nonlocal previous_diff, signal_count, bot_position_id
            if stop.is_set() or busy.locked() or not state.synchronized:
                return
            price = state.prices.get(args.symbol)
            if not price:
                return
            bid = price.get("bid")
            ask = price.get("ask")
            if bid is None or ask is None:
                return
            mid = (float(bid) + float(ask)) / 2
            fast.append(mid)
            slow.append(mid)
            if len(slow) < args.slow:
                return

            diff = average(fast) - average(slow)
            if previous_diff is None or diff == 0 or previous_diff == 0 or (diff > 0) == (previous_diff > 0):
                previous_diff = diff
                return
            want = "buy" if diff > 0 else "sell"
            previous_diff = diff

            async with busy:
                if stop.is_set() or signal_count >= args.max_signals:
                    stop.set()
                    return
                try:
                    health = await acc.health()
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    print(f"Stopping because health could not be verified ({type(exc).__name__}).")
                    stop.set()
                    return
                if health.get("status") != "healthy" or not health.get("trading_enabled", True):
                    print(f"Skipping crossover because health is {health.get('status')}.")
                    return

                seq = frame.get("seq") if isinstance(frame.get("seq"), int) else None
                mine = [p for p in state.positions.values() if p.get("symbol") == args.symbol]
                current = position_side(mine[0]) if mine else None
                if current == want:
                    return
                if mine and not bot_position_id:
                    print(f"Skipping crossover because {args.symbol} already has a position this example did not open.")
                    return
                if bot_position_id and not await close_bot_position(seq, "moving-average direction flip"):
                    return

                action = "ORDER_TYPE_BUY" if want == "buy" else "ORDER_TYPE_SELL"
                idem = mutation_key("open", seq)
                try:
                    result = await acc.trade(
                        {"actionType": action, "symbol": args.symbol, "volume": args.volume},
                        idempotency_key=idem,
                        reason=f"educational MA crossover {want}",
                    )
                except OutcomeUnknown:
                    signal_count += 1
                    count = await position_count_for_report(acc)
                    print(
                        f"Order outcome is unknown for key {idem}. Inspect {count} positions "
                        "before any retry. Stopping."
                    )
                    stop.set()
                    return
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    print(f"Order call failed before a confirmed outcome ({type(exc).__name__}). Inspect the account. Stopping.")
                    stop.set()
                    return

                outcome = result.get("outcome")
                signal_count += 1
                print(
                    f"Signal {signal_count}: {want} {args.volume} {args.symbol}; "
                    f"outcome={outcome} numericCode={result.get('numericCode')} key={idem}"
                )
                if outcome == "unknown":
                    count = await position_count_for_report(acc)
                    print(f"Order outcome is unknown. Inspect {count} positions before any retry. Stopping.")
                    stop.set()
                    return
                if completed(result):
                    bot_position_id = str(result.get("positionId") or "") or bot_position_id
                if signal_count >= args.max_signals:
                    stop.set()

        stream = acc.stream(market_data=[{"symbol": args.symbol, "subscriptions": [{"type": "quotes"}]}])
        stream.on("subscribed", note_stream_session)
        stream.on("synchronizationStarted", note_stream_session)
        try:
            try:
                await stream.start()
                await stream.wait_synchronized()
                stream.on("prices", on_prices)
                try:
                    await asyncio.wait_for(stop.wait(), timeout=args.max_runtime_seconds)
                except asyncio.TimeoutError:
                    print(f"No completed signal within {args.max_runtime_seconds:g} seconds.")
            finally:
                if busy.locked():
                    print("Waiting for the in-flight trading decision to finish before shutdown.")
                    async with busy:
                        pass
                try:
                    await stream.close()
                except Exception as exc:
                    print(f"Stream close failed ({type(exc).__name__}); continuing with account cleanup.")
        finally:
            if bot_position_id and close_failed:
                print(f"Leaving sandbox position {bot_position_id} open because its close outcome was not confirmed.")
            elif bot_position_id and not args.no_close_on_exit:
                await close_bot_position(None, "example shutdown cleanup")
            elif bot_position_id:
                print(f"Leaving sandbox position {bot_position_id} open because --no-close-on-exit was set.")

    print(f"Finished after {signal_count} signal(s).")
    return 0


def main() -> None:
    args = parse_args()
    try:
        raise SystemExit(asyncio.run(run_bot(args)))
    except KeyboardInterrupt:
        raise SystemExit(130)


if __name__ == "__main__":
    main()
