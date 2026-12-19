# Build a MetaTrader trade copier architecture

A trade copier looks simple from the outside: one master account trades and follower accounts receive the same instruction. A reliable copier is mostly an operations and data-integrity system. The hard parts are account state, symbol differences, sizing, failure handling, risk controls, and evidence.

This guide is platform neutral, with examples for MetaTrader 4 and MetaTrader 5. It is educational software architecture, not financial advice.

## Start with the operating model

Write down who owns each decision before choosing infrastructure:

- Is the master a person, a strategy, or several strategy accounts?
- Does every follower belong to the same person, or to different students?
- Are followers allowed to choose their own sizing and risk limits?
- Who can pause or revoke copying?
- Is the copier a personal utility, a prop-firm tool, or a branded student product?
- Which jurisdictions and platform rules apply to the service?

Copying between accounts owned by different people can create contractual, licensing, or prop-firm compliance questions. Software does not answer those questions by itself.

## Core components

A production copier normally has these separate parts:

1. **Master event source.** Detects new, modified, filled, cancelled, and closed master trades.
2. **Account state reader.** Reads master and follower positions, orders, balances, margin state, and symbol specifications.
3. **Normalization layer.** Maps symbol names, contract sizes, digits, volume steps, netting or hedging modes, and broker-specific execution behavior.
4. **Sizing engine.** Converts master volume into the follower's intended volume using fixed lot, multiplier, balance proportional, or risk percent logic.
5. **Risk policy engine.** Applies follower limits such as maximum lot, exposure, daily loss, drawdown, symbol restrictions, and revocation.
6. **Execution gateway.** Sends the follower instruction exactly once and records the broker result.
7. **Outcome ledger.** Stores filled, skipped, failed, unknown, partial, and manually changed outcomes with reasons.
8. **Operator interface.** Shows account health, skipped instructions, copy errors, and the evidence needed for support.

Do not hide uncertain outcomes. If the network or broker response is ambiguous after an order may have been sent, record `unknown` and inspect account state before retrying.

## MetaTrader details that break naive copiers

### Netting and hedging

MetaTrader 5 supports different position accounting modes. In a netting account there is normally one net position per symbol. In a hedging account, multiple positions can exist in both directions. MetaQuotes documents this distinction in its [general trading concept guide](https://www.metatrader5.com/en/terminal/help/trading/general_concept). A copier that assumes every account behaves the same way can close the wrong position or combine exposures incorrectly.

### Symbol names and contract sizes

Brokers can use suffixes, different contract sizes, different tick values, and different volume steps. `XAUUSD` on one broker is not automatically the same contract as `XAUUSD.pro` or a gold CFD on another broker. Read the follower symbol specification before converting volume.

### Minimum volume, maximum volume, and step

A proportional calculation can produce a volume below the broker minimum. Silently rounding it up can increase risk beyond the user's intent. A safer design skips the instruction and records the reason unless the user explicitly configured rounding behavior.

### Market state and slippage

A master fill does not guarantee the same follower fill. Spread, slippage, requotes, partial fills, margin, and market closure can change the result. Copy state should therefore be outcome based, not merely instruction based.

### Pending orders

Pending orders need lifecycle handling: placement, modification, expiry, cancellation, and triggering. A filled pending order may need to become a position copy rather than another pending order.

## Sizing modes

Common modes have different failure modes:

| Mode | Useful when | Main risk |
| --- | --- | --- |
| Fixed lot | The follower should always use one configured volume | Does not adapt to balance or master risk |
| Lot multiplier | The master's sizing is deliberate and followers need a proportion | Contract conversion and minimum volume errors |
| Balance proportional | Follower accounts vary materially in size | Balance moves and small accounts hit minimum volume |
| Risk percent | The strategy uses reliable stop losses | Missing stop, wrong pip value, slippage, or gap risk |

Every mode still needs a follower maximum lot cap. Cap before sending to the broker, and record whether the cap changed the intended volume.

## Idempotency and audit evidence

A copier must treat retries as normal. Networks fail, containers restart, and users refresh pages.

Each copy instruction should have a stable idempotency key derived from the master event and follower target. Repeating the same instruction must return the original result rather than placing a second trade. Every mutation should carry an actor and reason, and the audit record should include:

- master event identifier,
- follower account,
- intended volume before caps and conversion,
- final requested volume,
- broker result,
- error or skip reason,
- whether the final state was verified from account data.

Tickwire's hosted MetaTrader API is built around this operating model: idempotent order execution, truthful outcome states, audit records, account health, and REST or WebSocket access. Start with the [free sandbox](https://tickwire.io/docs/sandbox/) and the [Tickwire documentation](https://tickwire.io/docs/) before connecting any live account.

## Failure handling matrix

Design these cases explicitly:

| Event | Safe behavior |
| --- | --- |
| Master trade detected twice | Same idempotency key, no duplicate follower order |
| Follower terminal disconnected | Skip or queue according to explicit policy, never pretend copied |
| Broker rejects volume | Record exact rejection and keep evidence |
| Order request times out | Mark unknown, inspect positions before retrying |
| Master closes while follower is offline | Reconcile state honestly; do not invent a copy fill |
| Partial follower fill | Record actual filled volume and remaining exposure |
| Follower changes the trade manually | Detect divergence and surface it to the operator |

A copier that only logs successful instructions will fail support investigations exactly when real money is involved.

## Risk controls are separate from copying

Copy execution answers: “Was this instruction delivered and what happened?” Risk enforcement answers: “Should this account be allowed to keep or increase this exposure?” Keep them separate.

Useful follower-side guardrails include maximum lot, maximum positions, symbol restrictions, daily loss, drawdown, exposure caps, copying pause, and access revocation. These controls reduce operational risk, but they cannot guarantee that a loss limit will never be exceeded because gaps, slippage, disconnections, and broker execution still exist.

## When not to build it yourself

Build your own copier when you need a custom execution workflow, have engineering capacity, and can operate terminal connectivity, reconciliation, monitoring, and support.

Do not build everything from scratch when the actual product is a mentor community rather than copying infrastructure. [Tickwire Mentor](https://mentor.tickwire.io) uses Tickwire cloud MetaTrader connectivity for white-label MT4 and MT5 copy trading portals with student access, risk settings, journals, and signals. Its public launch is scheduled for 5 January 2027. The [free copy trading tools](https://mentor.tickwire.io/copy-trading-tools) are already available for sizing, slippage, drawdown, cost, revenue, and guardrail policy planning.

## Safe implementation order

1. Use demo accounts only.
2. Read accounts, positions, orders, symbols, and health before any order route.
3. Implement one master and one follower.
4. Add idempotency and outcome storage before sizing complexity.
5. Test duplicate events, disconnections, rejects, unknown outcomes, and restarts.
6. Add follower risk caps and revocation.
7. Test netting and hedging behavior separately.
8. Test several brokers and symbol specifications.
9. Only then consider live accounts, with small size and explicit user consent.

The safe order is slow, but it prevents the most expensive copier bugs: duplicate orders, invisible skips, false success states, and support teams having no evidence.
