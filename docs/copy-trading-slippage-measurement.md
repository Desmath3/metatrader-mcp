# MetaTrader copy trading slippage measurement guide

Copy trading slippage is the execution difference between a master account and a follower account. It is not the same thing as latency, spread, or lost profit. Latency is delay. Spread is the distance between bid and ask. Slippage is the signed difference between two execution outcomes after the trade is copied.

This guide gives a practical measurement model for MetaTrader 4 and MetaTrader 5 copy systems. It is educational software documentation, not financial advice. It does not predict execution quality or guarantee a maximum cost.

## Measure real fills before estimating anything

The best evidence is a record of real master and follower order events. Do not start by comparing the master's fill with a follower quote captured at a different time. Quote movement creates noise that is not copy slippage.

Record these fields for every copy attempt:

| Field | Why it matters |
| --- | --- |
| Master order or deal id | Matches the master event. |
| Follower order or deal id | Matches the copied event. |
| Copy correlation id | Joins master and follower records even when broker ids differ. |
| Symbol on each account | Handles broker suffixes and different contract specifications. |
| Side and volume | A buy and sell use opposite price directions. |
| Master open price and time | Establishes the master execution. |
| Follower open price and time | Establishes the copied execution. |
| Master close price and time | Needed for round-trip measurement. |
| Follower close price and time | Needed for round-trip measurement. |
| Bid and ask around each fill | Separates spread conditions from price movement. |
| Copy latency in milliseconds | Explains timing without treating latency as slippage itself. |
| Status and reason | Keeps skipped, rejected, partial, and unknown outcomes visible. |

A skipped or rejected copy is not zero slippage. It is a separate execution outcome. Count it separately.

## Use a consistent sign convention

Use positive numbers for worse follower execution and negative numbers for better follower execution. Write the convention beside every report because different tools use the opposite sign.

For entry fills:

```text
buy entry slippage in price units = follower entry ask - master entry ask
sell entry slippage in price units = master entry bid - follower entry bid
```

For exit fills, the closing trade is in the opposite direction:

```text
buy position exit slippage in price units = master exit bid - follower exit bid
sell position exit slippage in price units = follower exit ask - master exit ask
```

These formulas compare fills in the same direction of market exposure. They assume both accounts trade the same instrument economics. If contract size, tick value, or currency differs, convert the monetary result for each follower rather than comparing only price units.

## Convert price difference to money

First convert the price difference to pips or points using the follower symbol specification:

```text
slippage in pips = slippage in price units ÷ pip size
```

Then estimate the monetary effect:

```text
entry cost = entry slippage in pips × pip value per 1.00 lot × follower lots
exit cost = exit slippage in pips × pip value per 1.00 lot × follower lots
round-trip cost = entry cost + exit cost
```

Positive cost means worse follower execution. Negative cost means better follower execution.

Pip size and pip value are symbol and broker specific. On many five-digit major forex symbols, one pip is ten points, but that is not universal. Gold, indices, crypto CFDs, and symbols with different digits need the broker's actual tick size, tick value, and contract size. Do not apply a fixed EURUSD assumption to every symbol.

### Worked example

Assume:

```text
master buy entry ask = 1.10000
follower buy entry ask = 1.10003
pip size = 0.0001
follower volume = 0.50 lots
pip value per 1.00 lot = 10 follower-account currency units
```

Then:

```text
entry slippage = 1.10003 - 1.10000 = 0.00003
entry slippage in pips = 0.00003 ÷ 0.0001 = 0.3 pips
entry cost = 0.3 × 10 × 0.50 = 1.50 follower-account currency units
```

Because the value is positive, the follower fill was worse by 0.3 pips. A follower fill of 1.09998 would have produced `-0.2` pips, meaning a better fill, not an error.

## Do not double count spread

A measured fill difference already includes the spread present in those fill prices. Do not add a separate spread difference to measured slippage. That double counts part of the execution cost.

Spread comparison is still useful as diagnostic evidence:

```text
spread difference = follower spread - master spread
```

Use it to explain why two brokers or symbols filled differently. Keep it as a separate field rather than adding it to raw measured slippage.

A latency estimate is different because there is no measured follower fill. A simple sensitivity estimate can use:

```text
estimated movement per fill in pips = latency in seconds × price speed in pips per second
round-trip movement estimate = 2 × estimated movement per fill
round-trip latency drag estimate = round-trip movement estimate + follower-minus-master spread difference
```

This is only a sensitivity model. A 150 millisecond delay does not guarantee a fixed amount of slippage. The result depends on how fast the market is actually moving and whether price moves for or against the follower.

## Report distributions, not only averages

Averages can hide important behavior. Favorable and adverse fills can cancel each other even when followers experience large absolute differences. Report at least:

- count of copied, skipped, rejected, partial, and unknown outcomes;
- mean signed slippage;
- median signed slippage;
- 90th percentile absolute slippage;
- adverse slippage total;
- favorable slippage total;
- round-trip cost in follower account currency;
- latency distribution beside, not inside, the slippage distribution.

Use enough samples before drawing conclusions. A handful of trades during quiet market conditions does not prove copy quality during news, rollover, thin liquidity, or fast markets.

## Edge cases that distort measurement

### Partial fills

If the follower receives a partial fill, compare only the filled volume for price slippage and record the unfilled volume separately. Treating the missing volume as zero slippage hides execution risk.

### Different contract sizes

Two symbols can share a display name while using different contract sizes. Convert exposure before comparing monetary results. The [copy trading lot sizing guide](copy-trading-lot-sizing.md) covers contract conversion and broker volume constraints.

### Different account currencies

A pip value in one account currency is not directly comparable with a pip value in another. Convert monetary values with a stated conversion rate before aggregating followers.

### Netting and hedging differences

A netting account can reduce or close an existing position when an opposite trade arrives. A hedging account can hold separate opposite positions. Copy event matching must account for this difference before entry and exit slippage are compared.

### Unknown outcomes

If the copy system cannot prove whether an order reached the broker, the outcome is unknown. It is not automatically a failure and it is not proof of success. Reconcile positions and orders before retrying because a blind retry can duplicate exposure.

## A minimum evidence table

A spreadsheet or database table can start with these columns:

```text
copy_id,master_order_id,follower_order_id,master_symbol,follower_symbol,side,
master_entry_price,follower_entry_price,master_exit_price,follower_exit_price,
follower_volume,pip_size,pip_value_per_lot,master_spread,follower_spread,
copy_latency_ms,status,reason,measured_at
```

The row is evidence, not a complete risk system. Protective rules, maximum volume checks, symbol mapping, idempotency, and reconciliation still matter.

## Use the free calculator and templates

Tickwire Mentor provides a free browser-based [copy trading slippage calculator](https://mentor.tickwire.io/copy-trading-slippage-calculator). It does not connect to a broker or save account data. It uses the same important distinction: measured fill differences already include spread, while the spread input is used only for latency sensitivity estimates.

Useful related resources:

- [Copy trading slippage calculator](https://mentor.tickwire.io/copy-trading-slippage-calculator)
- [Slippage log CSV template](https://mentor.tickwire.io/copy-trading-slippage-log-template.csv)
- [Slippage log JSON template](https://mentor.tickwire.io/copy-trading-slippage-log-template.json)
- [Copy trading lot sizing formulas](copy-trading-lot-sizing.md)
- [Trade copier architecture guide](copy-trading-architecture.md)
- [Tickwire documentation](https://tickwire.io/docs/)

## Official MetaTrader references

MetaTrader execution behavior depends on the broker, symbol, execution mode, and order type. MetaQuotes documents deviation, requotes, filling behavior, and trade request fields here:

- [MetaTrader 5 executing trades](https://www.metatrader5.com/en/terminal/help/trading/performing_deals.md)
- [MQL5 trade request structure](https://www.mql5.com/en/docs/constants/structures/mqltraderequest)

Those references explain platform mechanics. They do not measure any particular copier. Real copy quality still has to be measured from real master and follower outcomes.
