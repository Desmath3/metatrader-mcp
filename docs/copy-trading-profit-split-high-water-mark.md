# Copy trading profit split and high-water mark guide

A copy trading profit split is a contractual share of trading profit paid to a strategy provider. A high-water mark is a loss-recovery rule: the provider is paid only on profit above the highest agreed reference point, not on every positive period.

This guide explains the arithmetic for MetaTrader copy trading businesses. It is educational software documentation, not legal, tax, investment, or fee-disclosure advice. Providers must follow the exact terms shown to their customers.

## Start with the contract, not the label

Two products can both say "20 percent performance fee" and calculate different amounts. Before calculating anything, record these terms:

| Term | Question to answer |
| --- | --- |
| Calculation period | Daily, weekly, monthly, quarterly, or on redemption? |
| Starting reference | Initial deposit, opening NAV, or another value? |
| High-water mark basis | Gross peak before the fee or net equity after the fee? |
| Loss recovery | Must earlier losses be recovered before another fee? |
| Reset rule | Can the high-water mark move downward, and under what disclosure? |
| Deposits | Are new deposits excluded from performance profit? |
| Withdrawals | How are withdrawals and partial redemptions treated? |
| Open trades | Is equity, balance, or NAV used? Are unrealized profits included? |
| Negative periods | Are losses carried forward in full? |
| Fee timing | Is the fee deducted before or after the new peak is recorded? |
| Currency conversion | Which account currency and conversion date apply? |

Do not assume that a platform subscription is a performance fee. Tickwire Mentor's public plans are flat software subscriptions. They are not automated trading-profit deductions, a PAMM, a pooled investment account, or a profit-sharing contract.

## Basic high-water mark arithmetic

A simple period calculation is:

```text
gross before fee = starting equity × (1 + period return)
excess above high-water mark = max(0, gross before fee - high-water mark)
performance fee = excess above high-water mark × performance fee rate
ending equity = gross before fee - performance fee
```

The high-water mark only increases when the contract says a new peak has been reached. It does not decrease just because the account loses money. A downward reset is a different and much more sensitive contractual term.

## Gross-peak and net-equity conventions differ

Providers can define the new peak in at least two ways:

1. **Gross peak before the fee.** If gross equity reaches a new high, that gross amount becomes the next high-water mark.
2. **Net equity after the fee.** The fee is deducted first, and the lower net equity becomes the next high-water mark.

Those conventions can produce different future fees even when the same returns and fee rate are used. The customer-facing terms must say which one applies.

### Worked example

Assume:

```text
starting capital = 10,000
performance fee = 20 percent
period returns = +15 percent, -10 percent, +8 percent, +12 percent
new peak valuation = gross peak before the fee
```

Period 1 reaches 11,500 before the fee. The excess over the 10,000 starting high-water mark is 1,500, so the fee is 300. Ending equity is 11,200. Under the gross-peak convention, the high-water mark becomes 11,500.

Period 2 loses 10 percent. No fee is charged.

Period 3 gains 8 percent, but the account remains below the earlier 11,500 peak. No fee is charged even though the period was profitable. This is the central customer protection created by a high-water mark.

Period 4 gains 12 percent and reaches 12,192.768 before the fee. Only the 692.768 excess above the 11,500 peak is fee bearing. At 20 percent, the fee is about 138.55, not 20 percent of the whole period gain.

## Compare the fee with no high-water mark

A useful audit check is to calculate the same return series twice:

1. With the contractual high-water mark.
2. Charging the same percentage on every positive period.

The difference is the amount the high-water mark protected in that scenario. It is not a promise of future savings. A different return sequence can produce a different result.

## Do not confuse these separate charges

| Charge | What it pays for |
| --- | --- |
| Performance fee or profit share | A contractual share of trading profit, when the product has one. |
| Software subscription | Access to copy trading software, portal hosting, automation, or administration. |
| Student subscription | Access to a mentor's content, community, signals, or copying service. |
| Broker spread, commission, and swap | Trading execution and account costs charged by the broker. |
| Slippage | Execution difference caused by market movement, liquidity, latency, or broker conditions. |

A copy trading portal can charge flat software fees while the mentor separately charges students for access. Neither is automatically a performance fee. The legal and tax treatment depends on the actual contract and jurisdiction.

## Operational evidence to keep

For every calculation date, keep:

- Starting and ending equity, balance, or NAV.
- The prior high-water mark.
- The exact valuation convention used.
- Period return and cash-flow adjustments.
- Deposits, withdrawals, and corrections.
- The calculated excess above the high-water mark.
- Fee rate, fee amount, rounding rule, and currency.
- The new high-water mark.
- The customer-facing disclosure version in force.
- Any manual override, who approved it, and why.

Store enough evidence to reproduce the number later. Do not keep only the final invoice amount.

## Free calculator

Use the [copy trading profit split calculator](https://mentor.tickwire.io/copy-trading-profit-split-calculator) to model multi-period returns, compare gross-peak and net-equity valuation, and estimate the difference between high-water mark billing and charging every positive period.

The calculator is educational arithmetic. It does not implement any one provider's legal terms, and it does not calculate or deduct fees from investor accounts.

## Official and regulatory reading

- [Investor.gov hedge funds overview](https://www.investor.gov/introduction-investing/investing-basics/glossary/hedge-funds): explains that hedge fund performance fees may be limited by measures such as high-water marks and that fees can significantly reduce investor returns.
- [New Zealand FMA performance fee guidance](https://www.fma.govt.nz/assets/Information-sheets/160225-Infosheet-Performance-Fee-Disclosure.pdf): describes a high-water mark as the highest value achieved on previous performance-fee calculation dates and explains that losses must be recovered above that mark before further performance fees.
- [Bybit Copy Trading Pro profit sharing](https://www.bybit.com/en/help-center/article/Copy-Trading-Pro-Profit-Sharing-Explained): an example of a platform-specific NAV, share, calculation-date, investment, and high-water mark model. It is not a universal industry rule.

Platform examples can differ sharply. Always use the contract and disclosure for the product actually being offered.
