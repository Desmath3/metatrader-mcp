# MetaTrader prop firm copy trading risk rules guide

Copying a trade does not copy the prop firm context. The master account may be a personal account with no daily loss rule, while the follower account may be an evaluation or funded account with strict loss, trailing drawdown, news, consistency, and position rules. A copier therefore has to treat the follower account as its own risk environment.

This guide explains how to model common prop firm loss rules before copying trades on MetaTrader 4 or MetaTrader 5. It is educational software documentation, not financial advice, legal advice, or a statement that any particular prop firm uses a particular rule. Always read the firm's own current agreement, dashboard, reset time, and breach definitions.

## Start with the exact rule basis

Two firms can advertise the same percentage and calculate it differently. Before configuring protection, record these fields in writing:

| Field | Questions to answer |
| --- | --- |
| Loss metric | Is the rule based on balance, equity, the higher of the two, or closed profit and loss only? |
| Floating profit and loss | Do open positions count immediately, only at day end, or only after closing? |
| Daily reference | Is the daily loss measured from initial account size, start-of-day balance, start-of-day equity, prior day end balance, prior day end equity, or the higher of two values? |
| Reset time | When does the trading day reset, in which timezone, and does the platform server time differ from that timezone? |
| Maximum loss model | Is the maximum loss static, trailing continuously, trailing only at end of day, or trailing until it locks at the starting balance? |
| Peak reference | Does the trailing peak use balance, equity, closed profit, or end-of-day values? |
| Cost treatment | Are commission, swap, fees, and credits included? |
| Breach test | Is the account breached when equity touches the level, crosses it, closes below it, or ends the day below it? |
| Manual and copied trades | Does the firm distinguish them, or do all positions count toward the same account limits? |
| Other restrictions | Are there news, weekend holding, maximum position size, consistency, martingale, arbitrage, copy trading, or expert advisor restrictions? |

If any answer is unknown, the correct configuration is unknown. Do not guess. Use a demo account or a larger safety buffer until the firm confirms the rule in writing.

## Balance and equity are not interchangeable

MetaTrader exposes both balance and equity. MQL5 documents `ACCOUNT_BALANCE` as the account balance in the deposit currency and `ACCOUNT_EQUITY` as account equity in the deposit currency in the [account properties reference](https://www.mql5.com/en/docs/constants/environment_state/accountinformation). MQL4 exposes the same concepts through [AccountBalance](https://docs.mql4.com/account/accountbalance) and [AccountEquity](https://docs.mql4.com/account/accountequity).

A simple interpretation is:

```text
balance = closed account balance, subject to the broker's exact accounting
equity = balance plus floating profit and loss and other server-defined adjustments
```

The exact treatment of credit, commission, swap, and other adjustments can depend on broker and platform accounting. A risk system should store the raw balance, equity, profit, credit, currency, and timestamp it used rather than storing only a derived loss percentage.

## Daily loss floor

A generic daily loss level is:

```text
daily loss amount = daily loss percent × daily reference value
daily breach level = daily reference value - daily loss amount
```

The difficult part is choosing `daily reference value`. Examples of possible references are:

```text
initial account size
start-of-day balance
start-of-day equity
prior day end balance
prior day end equity
max(start-of-day balance, start-of-day equity)
```

When a firm uses the higher of balance and equity, the conservative reference is the larger value because profit can increase the amount that may be lost before breach. That is not automatically safer for the trader. It means a winning open position can raise the reference and create more nominal room while still leaving the account exposed to a reversal.

### Daily loss example

Assume:

```text
start-of-day balance = 100000
start-of-day equity = 103000
daily loss percent = 5 percent
rule basis = higher of balance and equity
```

Then:

```text
daily reference value = max(100000, 103000) = 103000
daily loss amount = 103000 × 0.05 = 5150
daily breach level = 103000 - 5150 = 97850
```

If the firm instead uses start-of-day balance, the breach level would be `95000`. Using the wrong basis changes the level by `2850` in this example.

## Static maximum loss floor

A static maximum loss does not move when the account gains or loses after the reference is established:

```text
maximum loss amount = maximum loss percent × initial reference value
static breach level = initial reference value - maximum loss amount
```

Example:

```text
initial account size = 100000
maximum loss percent = 10 percent
static breach level = 100000 - (100000 × 0.10) = 90000
```

If current equity is `92500`, the room to the static floor is `2500` before any safety buffer.

## Continuous trailing maximum loss floor

A continuous trailing floor follows a peak reference value:

```text
maximum loss amount = maximum loss percent × initial reference value
trailing breach level = peak reference value - maximum loss amount
```

Some firms trail from peak equity. Others use peak balance, closed profit, or another definition. The percentage may be based on initial account size rather than the peak, so do not multiply by the peak unless the firm's rule explicitly says so.

Example using a fixed cash allowance from the initial account size:

```text
initial account size = 100000
maximum loss percent = 6 percent
fixed allowance = 6000
peak reference value = 106000
trailing breach level = 106000 - 6000 = 100000
```

Some trailing rules lock at the initial balance. In that case:

```text
locked trailing breach level = min(trailing breach level, initial reference value)
```

Other rules do not lock. Never assume the lock exists.

## End-of-day trailing floor

An end-of-day trailing rule updates the peak only after the trading day closes, rather than continuously during the day. A simple model is:

```text
today peak reference = max(prior end-of-day peak, end-of-day balance or equity)
new breach level = today peak reference - fixed allowance
```

Intraday equity spikes may not move the floor if the rule is genuinely end-of-day based. However, intraday losses still matter because the current equity can hit the existing floor before the end-of-day update. A copier cannot treat an end-of-day rule as permission to ignore intraday loss.

The reset time and timezone are part of the rule. MetaTrader server time is broker controlled. Do not assume it is UTC or the same timezone used by the prop firm dashboard.

## Binding floor and remaining room

When both daily and maximum loss rules exist, the binding floor is usually the highest breach level because it is encountered first as equity falls:

```text
binding breach level = max(daily breach level, maximum loss breach level)
remaining room = current monitored value - binding breach level
```

The monitored value must match the firm's breach metric. If the firm breaches on equity, use equity. If it uses closed balance only, equity-based protection is still conservative for open floating loss, but it is not the same measurement.

Example:

```text
current equity = 102000
daily breach level = 97850
maximum loss breach level = 100000
binding breach level = max(97850, 100000) = 100000
remaining room = 102000 - 100000 = 2000
```

A risk system should not use all `2000` as available trade risk. It needs a safety buffer for slippage, spread, commission, gaps, partial closes, delayed copy events, rejected close instructions, and market closure.

## Position size cap from remaining room

A simple maximum copied volume can be estimated from the remaining room and the stop loss cost per lot:

```text
usable risk = remaining room - safety buffer
maximum volume = usable risk ÷ (stop loss distance in pips × pip value per 1.00 lot)
```

This is only valid when the stop loss exists, the pip value is correct for the follower account and symbol, and the stop loss is actually executable. Slippage, gaps, missing stop loss data, partial fills, broker rejection, and market closure can make realized loss larger.

If `usable risk` is zero or negative, the correct copied volume is zero. The copier should skip or block new exposure and follow the configured close or pause policy. It should not round up to the broker minimum.

## Why copy trading makes these rules harder

Copy systems add operational risk on top of market risk:

- The master may enter before the follower has enough rule room.
- The follower may receive a different volume because of minimum, maximum, or step constraints.
- A follower close may fail even when the master closes successfully.
- Latency and slippage can increase loss beyond the planned stop cost.
- A partial fill can leave residual exposure.
- Symbol names, tick values, contract sizes, and digits can differ across brokers.
- Multiple master accounts can create overlapping exposure in the same follower account.
- Manual trades in the follower account still count toward firm-level risk.
- MT5 netting combines exposure by symbol, while hedging can hold separate positions. A copy close can reduce or reverse exposure rather than simply deleting a matching ticket.
- A copied account restart can miss events unless the system reconciles open positions and copy state after reconnecting.

The correct unit of protection is therefore the follower account, not only one copied position or one master strategy.

## Evidence a copier should record

For each follower account and each protective decision, store:

| Evidence | Purpose |
| --- | --- |
| Balance, equity, profit, credit, currency, and timestamp | Reconstructs the measured account state. |
| Daily reference value and rule basis | Shows why the daily floor was calculated. |
| Peak reference value and update model | Shows how trailing floor movement was calculated. |
| Binding floor and remaining room | Makes the protective decision auditable. |
| Configured safety buffer | Separates the firm rule from the operator's extra caution. |
| Every master and follower correlation id | Connects source events to copied exposure. |
| Requested and executed volume | Reveals rounding, caps, minimums, and partial fills. |
| Open, modify, close, skip, reject, and unknown outcomes | Prevents silent unmanaged exposure. |
| Position reconciliation snapshot after reconnect | Shows recovery was based on evidence. |
| Rule version and source note | Records which written firm rule was modelled. |

Unknown states should remain unknown. A copy system should not mark a close successful merely because an instruction was sent.

## A practical pre-copy checklist

1. Write down the firm's exact daily and maximum loss rule, including metric, reference, reset time, cost treatment, and breach test.
2. Confirm whether copy trading, expert advisors, trade copiers, news trading, weekend holding, and multiple accounts are allowed.
3. Calculate the daily and maximum floors before enabling copying.
4. Add an explicit safety buffer below the firm floor.
5. Test open, modify, partial close, close, reject, disconnect, restart, and reconciliation behavior on demo accounts.
6. Test one master and multiple masters separately.
7. Verify that manual trades are included in account-level exposure where the firm counts them.
8. Monitor the first live trades with small size and compare the copier's floor with the prop firm dashboard.
9. Stop copying when evidence is missing, conflicting, or stale.
10. Recheck the rules whenever the firm changes its terms or dashboard wording.

## Free checking tool

The public [prop firm drawdown calculator](https://mentor.tickwire.io/prop-firm-drawdown-calculator) can be used to compare daily, static, trailing, and end-of-day loss-rule room before copying trades. It uses only entered assumptions and does not connect to a broker or verify a specific firm's current rules.

The calculator is a checking aid, not a guarantee. The firm dashboard and written agreement remain the authoritative source when they conflict with a model.
