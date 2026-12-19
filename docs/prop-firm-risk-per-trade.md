# Prop firm risk per trade and losing streak arithmetic

A prop firm account does not only need a position size. It needs a position size that fits the remaining daily loss room, the remaining maximum-loss room, and the losing streak the trader is trying to survive. A size that looks small as a percentage of account balance can still be too large when several losses are planned for the same day or when the account is already close to a drawdown floor.

This guide is educational software documentation. It is not financial advice, a prop firm rulebook, or a promise that a stop loss will execute at its entered price. Always read the firm's current agreement, dashboard, reset time, breach metric, and equality rules.

## Two separate rule-room ceilings

Start with the room remaining under each rule, not the nominal headline percentage:

```text
daily limit amount = account size × daily loss percent
daily room left = daily limit amount - daily room already used

overall limit amount = account size × maximum loss percent
overall room left = overall limit amount - overall room already used or reduced
```

The exact reference value can differ by firm. Some firms use initial account size, some use a start-of-day value, and some use balance, equity, or the higher of the two. Treat the input as the room that remains under the firm's actual measurement, not as a universal percentage.

A simple conservative daily ceiling treats every planned trade in the day as a possible full loss:

```text
planned-day ceiling = daily room left ÷ planned trades per day
```

A simple losing-streak ceiling treats the chosen run of consecutive losses as a possible outcome:

```text
losing-streak ceiling = overall room left ÷ losing streak to survive
```

The conservative risk ceiling is the smaller positive ceiling:

```text
risk per trade ceiling = min(planned-day ceiling, losing-streak ceiling)
```

If one rule does not exist, it should be absent from the comparison. A zero percent input must mean "no such rule" only when the interface explicitly defines zero that way. It must not silently become zero remaining room, because that would make the calculator block all size for a rule the trader did not intend to model.

## Worked example

Assume:

```text
account size = 100000
daily loss limit = 3 percent
daily room used = 0
maximum loss limit = 10 percent
overall room used = 0
planned trades per day = 6
losing streak to survive = 4
```

Then:

```text
daily room left = 3000
overall room left = 10000
planned-day ceiling = 3000 ÷ 6 = 500
losing-streak ceiling = 10000 ÷ 4 = 2500
risk per trade ceiling = min(500, 2500) = 500
```

The daily rule binds first in this example. Risking `500` per trade means six full losses in the same day exactly consume the modelled daily room. Equality is not a safety margin. Spread, slippage, commission, gaps, or worse follower execution can push realized loss beyond the line. Use a lower value when a buffer is needed.

## Convert risk into units only after the ceiling

The cash ceiling is not itself a position size. Convert it with the stop distance and the value of one point or pip for one unit:

```text
raw units = risk ceiling ÷ (stop distance × point value per unit)
```

Using the worked example:

```text
risk ceiling = 500
stop distance = 25 points
point value per unit = 10
raw units = 500 ÷ (25 × 10) = 2
```

Broker volume rules then matter:

```text
rounded units = floor(raw units ÷ broker unit step) × broker unit step
```

Never round up into more risk. If the rounded value is below the broker minimum, the correct output is zero or skip. If it exceeds the broker maximum, use the largest step-aligned size at or below the maximum. Equality with the risk ceiling is acceptable only when the exact arithmetic really fits. Binary floating-point rounding should not decide that boundary.

### Decimal-boundary example

In binary floating point, the expression `0.3 / 0.1` can evaluate as `2.9999999999999996` in JavaScript even though decimal arithmetic gives exactly `3`. A calculator that blindly floors after dividing can therefore skip a valid `3` unit position. A calculator that adds a fixed epsilon can make the opposite mistake and admit a size above the ceiling.

Implementation options include decimal arithmetic, integer step counts, exact rational arithmetic, or a well-tested decimal library. The important behavior is:

```text
if exact raw units = 3 and step = 0.1, accept 3
if exact raw units = 2.999999999999 and step = 0.1, use 2.9
do not use a tolerance that turns the second case into 3
```

## Losing streak probability is not rare just because the streak is short

If every trade is treated as independent and the loss probability is constant, the chance of at least one run of consecutive losses can be estimated with a no-run state recurrence. Let `win` be the win probability and `loss = 1 - win`. Track states `0...streak-1`, where the state is the current consecutive-loss count among sequences that have not yet reached the target streak.

For each additional trade:

```text
next[0] = sum(states) × win
next[k] = previous[k - 1] × loss for 1 <= k < streak
```

After `trades` trials, the probability of never reaching the target streak is the sum of all states. Therefore:

```text
streak probability = 1 - no-run probability
```

This is more informative than simply calculating `loss^streak`, because `loss^streak` is the probability that one particular block of trades all lose. It is not the probability that a run of that length occurs anywhere in a sequence.

Example with a 45 percent win rate, six trades in a day, and a four-loss target:

```text
loss probability = 0.55
probability of at least one 4-loss run in 6 trades ≈ 17.39 percent
```

If days were independent and each day had the same probability, the chance of at least one such day across 20 days would be approximated as:

```text
1 - (1 - 0.1739)^20 ≈ 97.8 percent
```

That number is not a forecast. It is a warning about how common losing runs are under simplified assumptions. Real trades are not independent, outcomes are not binary full-risk losses, win rates drift, and partial losses or profits change the path.

## Copy trading adds follower-specific constraints

In copy trading, the master's risk percentage does not determine the follower's rule room. Each follower can have:

- A different account size and currency.
- A different contract size or point value.
- A different broker minimum, maximum, and volume step.
- Different remaining daily and maximum-loss room.
- Different execution latency, spread, slippage, and fill quality.
- Different prop firm program rules.

A copier should calculate the follower volume after conversion and then validate that exact follower volume against the follower account's room. It should not pass the master's size through merely because the master is within its own limit. For prop firm followers, missing exact rule data means the correct answer is unknown, not safe.

## Operational checklist

Before using a risk-per-trade output:

1. Confirm whether the firm measures balance, equity, closed loss, or another value.
2. Confirm reset time, timezone, equality behavior, floating-profit treatment, and cost treatment.
3. Subtract already used room before sizing.
4. Decide the maximum number of independent full-risk losses planned for the day.
5. Choose the consecutive-loss streak the account must survive.
6. Convert cash risk into units using the follower's stop distance and point value.
7. Round down to the broker step. Never round up.
8. Skip if the rounded size is below the broker minimum.
9. Cap at the largest step-aligned size at or below the broker maximum.
10. Leave buffer for slippage, spread, commission, gaps, copy delay, and rejected instructions.
11. Record the assumptions and evidence used for the decision.

## Free calculator

Use the [prop firm risk per trade calculator](https://mentor.tickwire.io/prop-firm-risk-per-trade-calculator) to test these formulas in a browser. It calculates remaining room, the tighter planned-day or losing-streak ceiling, step-aligned units, loss counts, and losing-streak probability. It does not connect to a broker, verify a firm's live rules, or provide financial advice.

Related guides:

- [MetaTrader prop firm copy trading risk rules](prop-firm-copy-trading-risk-rules.md)
- [MetaTrader copy trading correlated risk](copy-trading-correlated-risk.md)
- [MetaTrader copy trading lot sizing formulas](copy-trading-lot-sizing.md)
