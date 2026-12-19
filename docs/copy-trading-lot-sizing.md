# MetaTrader copy trading lot sizing formulas

Copy trading sizing decides what volume a follower account should use after a master account trades. The decision is arithmetic, but the correct inputs are easy to mix up. Balance, equity, account currency, contract size, broker volume limits, stop distance, and pip value can all change the result.

This guide is educational software documentation for MetaTrader 4 and MetaTrader 5 copy systems. It is not financial advice and it does not guarantee execution, profit, or a maximum loss.

## Start with the master trade

At minimum, record these master inputs:

- master account balance,
- master account equity,
- master account currency,
- master trade volume in lots,
- master symbol contract size,
- open price and stop loss distance when risk-based sizing is used.

For each follower, record these inputs separately:

- follower balance,
- follower equity,
- follower account currency,
- follower symbol contract size,
- conversion rate into the master account currency where proportional sizing is used,
- pip value per 1.00 lot in the follower account currency where risk-based sizing is used,
- broker minimum volume, maximum volume, and volume step.

Do not assume that one symbol specification applies to every follower. Brokers can use different contract sizes, tick values, volume steps, suffixes, and account currencies. MetaQuotes documents these broker-controlled fields in the [symbol specification](https://www.metatrader5.com/en/terminal/help/trading/market_watch) and in the [MQL5 symbol properties](https://www.mql5.com/en/docs/constants/environment_state/marketinfoconstants).

## Common sizing formulas

### Fixed lot

```text
follower lots = configured fixed volume
```

Fixed lot is simple. It is useful for small tests or when the master's varying volume should not be copied. It does not adapt when follower equity changes.

### Lot multiplier

```text
follower lots = master lots × multiplier
```

A multiplier of 0.5 copies half the master volume. A multiplier of 2 copies double the master volume. Contract conversion is still needed when the master and follower symbols use different contract sizes.

### Balance proportional

```text
converted follower balance = follower balance × follower-to-master conversion rate
balance ratio = converted follower balance ÷ master balance
follower lots = master lots × sizing multiplier × balance ratio
```

Use conversion rate 1 when both accounts use the same currency. This mode scales by balance, not by current equity. Open trades can make equity materially different from balance.

### Equity proportional

```text
converted follower equity = follower equity × follower-to-master conversion rate
equity ratio = converted follower equity ÷ master equity
follower lots = master lots × sizing multiplier × equity ratio
```

Equity proportional sizing reacts to floating profit and loss. That can be desirable or dangerous depending on the operating model. It can reduce size after losses, but it can also increase size after floating gains. Do not confuse it with balance proportional sizing.

### Risk percent

```text
risk amount = follower equity × risk percent ÷ 100
follower lots = risk amount ÷ (stop distance in pips × pip value per 1.00 lot)
```

Example: follower equity is 10,000, risk is 1 percent, stop distance is 25 pips, and pip value is 8 per 1.00 lot.

```text
risk amount = 100
follower lots = 100 ÷ (25 × 8) = 0.50 lots
```

Risk percent sizing needs a real stop loss distance and a correct pip value. The pip measurement must match the instrument. For non-FX CFDs it can be safer to derive the same amount from broker tick size and tick value instead of assuming a universal pip definition. This calculation does not guarantee the loss will stay at that amount. Slippage, spread, gaps, partial fills, conversion-rate movement, and broker execution can change the final loss.

## Contract size conversion

Master-relative modes compare exposure, not merely the lot number. Convert contract size after the proportional calculation:

```text
contract-adjusted lots = proportional lots × master contract size ÷ follower contract size
```

Example: the calculation produces 1.00 follower lot, the master contract is 100,000 units, and the follower contract is 10,000 units.

```text
contract-adjusted lots = 1.00 × 100,000 ÷ 10,000 = 10.00 lots
```

This is not leverage multiplication for its own sake. It keeps the underlying unit exposure closer to the master-relative calculation. Confirm the broker specification instead of assuming both symbols mean the same thing.

Fixed lot and risk percent are normally already follower-specific. Fixed lot means the exact follower volume the operator configured. Risk percent derives volume from follower money at risk and follower pip value. Applying contract conversion again can double-count the difference.

## Broker volume constraints

Apply broker constraints after the intended calculation:

1. Round down to the broker volume step.
2. If the result is below the broker minimum, skip or follow an explicit user-configured rounding policy.
3. If the result is above the broker maximum, cap it or skip according to explicit policy.
4. Record the intended and final volumes separately.

Rounding up just to force a trade can increase risk beyond the follower's intent. A silent cap can also hide a material reduction in exposure. Both decisions need evidence.

## Worked multi-follower example

Assume:

- master balance: 20,000,
- master equity: 20,000,
- master volume: 1.00 lot,
- sizing multiplier: 1,
- master contract size: 100,000,
- follower contract sizes: 100,000,
- conversion rates: 1,
- stop distance: 20 pips,
- pip value: 10 per 1.00 lot,
- risk setting: 1 percent.

With balance proportional sizing, the intended follower volumes are:

| Follower balance | Intended volume |
| ---: | ---: |
| 5,000 | 0.25 lots |
| 20,000 | 1.00 lots |
| 100,000 | 5.00 lots |

With risk percent sizing and the example inputs, the intended volumes are the same because follower equity is assumed equal to follower balance here:

| Follower equity | Risk amount | Intended volume | Estimated loss at stop |
| ---: | ---: | ---: | ---: |
| 5,000 | 50 | 0.25 lots | 50 |
| 20,000 | 200 | 1.00 lots | 200 |
| 100,000 | 1,000 | 5.00 lots | 1,000 |

That equality is only a property of this simplified example. Balance proportional and risk percent answer different questions and normally diverge when stop distance, pip value, equity, or the risk setting changes.

You can test these examples in the free [copy trading lot size calculator](https://mentor.tickwire.io/copy-trading-position-sizing). It compares fixed lot, lot multiplier, balance proportional, and risk percent sizing across multiple follower examples, with separate contract sizes, conversion rates, pip values, and broker volume limits. No signup or broker connection is required.

## Common implementation mistakes

- Using balance when the intended formula says equity.
- Applying one shared pip value to followers with different account currencies or contract specifications.
- Applying contract conversion to fixed lot or risk percent a second time.
- Rounding below-minimum volume up without explicit user consent.
- Treating a calculated loss at stop as a guaranteed maximum loss.
- Assuming `EURUSD` or `XAUUSD` has the same specification at every broker.
- Ignoring whether the account is netting or hedging.
- Recording only the final requested volume and losing the pre-cap intended volume.

## Related architecture guide

Sizing is only one part of a copier. The companion [trade copier architecture guide](copy-trading-architecture.md) covers event detection, normalization, idempotency, failure states, risk controls, and audit evidence. Tickwire Mentor also publishes additional [free copy trading tools](https://mentor.tickwire.io/copy-trading-tools) for slippage, prop-firm drawdown, cost, revenue, and guardrail policy planning.
