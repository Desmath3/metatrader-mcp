# MetaTrader copy trading correlated risk guide

Copying one master trade across several follower accounts creates correlated risk. If the master trade hits its stop, every accepted follower copy can lose at the same time. The operational question is not only "what percent did the master risk?" It is "what does this one copied loser cost each follower, and how much rule room does it consume?"

This guide is educational software documentation. It is not financial advice, a prop firm rulebook, or a guarantee that protective instructions will execute in every market condition.

## Start with follower loss, not master loss

A simple per-follower loss estimate is:

```text
loss = stop distance in pips × pip value per 1.00 lot × copied lots
```

Use the copied volume after every sizing, conversion, rounding, cap, minimum-volume, and skip rule. Do not use the master volume if the copier would open a different follower volume.

Use a follower-specific pip value when account currency conversion or broker contract terms make it different. A shared pip value is only a shared modelling assumption, not a universal truth.

## Correlation is the multiplier

One controlled master loss can become many simultaneous follower losses:

| Master event | Operational result |
| --- | --- |
| One stop loss is hit | Every accepted follower copy can close at a loss in the same window. |
| One master trades several correlated symbols | Followers can hold correlated exposure across more than one position. |
| One copier fan-out is delayed | Followers may receive different fills even when the master order is controlled. |
| One follower rejects or skips a copy | Exposure becomes inconsistent with the master and with other followers. |
| One follower is close to a daily floor | A loss that is small in account currency can still consume most of the room that matters. |

Total copied loss across followers is the sum of the accepted follower losses. It is useful for operational stress testing, but it is not one pooled trading account and does not imply pooled customer money.

## Compare the loss with rule room

For prop firm or risk-limited accounts, estimate room before copying:

```text
room = current equity - active loss floor
```

Check both daily and maximum loss floors when both exist. The tighter positive room is usually the urgent constraint. If calculated room is zero or negative, the account is already at or below that floor. Do not treat a further copy as normal risk.

A loss exactly equal to remaining room is not safe room. Some firms treat equality as a breach. Even when they do not, spread, slippage, commission, swap, latency, and worse follower fills can push the realized result past the line.

Useful ratios are:

```text
room consumed percent = copied loss ÷ remaining room × 100
losses that fit = remaining room ÷ copied loss
```

These ratios are stress-test arithmetic. They do not predict the next trade.

## Account states to distinguish

| State | Meaning |
| --- | --- |
| No rule floor entered | The account may be personal or the floor was not modelled. Judge its equity impact separately. |
| Within room | The modelled loss is below the entered room, with buffer still available. |
| Elevated or high room use | One copied loss consumes a meaningful part of the available room. |
| One loss reaches floor | The modelled loss equals or exceeds remaining room. |
| Already at or below floor | The calculated room is zero or negative before the next copied loss. |

Do not label an account "within room" when no rule floor was entered. That would confuse missing data with safety.

## What the estimate excludes

A simple pip calculation does not include:

- Spread widening or thin liquidity.
- Slippage or gaps through the stop.
- Commission, swap, and conversion costs.
- Latency between master and follower.
- Order rejection, partial fills, requotes, or terminal disconnection.
- Broker contract-size and tick-value differences.
- The firm's exact reset timezone, balance-versus-equity reference, or open-trade treatment.
- Later rule changes by the firm.

Leave buffer. Verify current firm rules. Test the full copy path on demo accounts before using risk capital.

## Evidence to keep

For each copied decision, keep enough evidence to reconstruct why the size was allowed:

- Master symbol, direction, entry, stop, volume, and time.
- Follower copied volume after conversion and rounding.
- Pip value or tick value assumption.
- Account equity and each relevant floor reference.
- Daily and overall room used in the decision.
- Copy acceptance, rejection, skip, cap, or fallback behavior.
- Actual follower fill, close price, commission, swap, and slippage.
- Rule source and retrieval time for prop firm accounts.

This evidence matters because the intended copy and the executed copy can differ.

## Free calculator

Use the [copy trading risk calculator](https://mentor.tickwire.io/copy-trading-risk-calculator) to model one copied losing trade across multiple follower accounts, follower-specific pip values, daily room, overall room, aggregate equity impact, and immediate floor risk.

The calculator is educational arithmetic. It does not know a firm's live rule state and does not guarantee breach prevention.

## Official reading

- [FTMO trading objectives](https://ftmo.com/en/trading-objectives/): official public explanation of maximum daily loss and maximum loss calculations for relevant FTMO account types.
- [FundingPips account model comparison](https://help.fundingpips.com/hc/en-us/articles/48368490585105-Compare-Account-Models): official public comparison of account models and loss-rule examples. Check the current page because firm rules can change.
- [The5ers maximum drawdown answer](https://the5ers.com/futures-faqs/what-is-my-maximum-drawdown-loss/): official public example of a trailing drawdown reference. Program rules can differ.
