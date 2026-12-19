# Prop firm copy trading rules matrix for MetaTrader traders

Checked against public firm documentation on 19 December 2026. Firm dashboards, written terms, and support answers are authoritative. This guide is independent educational material, not legal advice and not firm approval.

Copy trading has two separate questions:

1. **Rule permission:** whose trading decision may be copied, in which direction, and under which program limits.
2. **Technical connection:** which platform the account uses, and whether the copier connection method itself is allowed.

A technically successful MT4 or MT5 copy does not prove rule permission. A written copier permission does not prove that a VPS, cloud connection, shared device, or third-party operator is allowed.

## Quick matrix

| Firm and product | Public own-account answer | Important restriction | Platform compatibility issue |
| --- | --- | --- | --- |
| FTMO Futures | Publicly permitted across accounts registered to the same trader when each account independently complies | Copying another trader is prohibited. Cross-account hedging or offsetting is prohibited. Copying does not pool or average account requirements | FTMO Futures lists NinjaTrader, Tradovate, and TradingView, not MT4 or MT5 |
| FTMO CFD and MetaTrader products | Do not assume the Futures answer transfers automatically | Public wording requires exact-product checking and written clarification when ambiguous | MT4 or MT5 access depends on the exact product and account |
| FundingPips | Copying between one's own FundingPips accounts under the same person is allowed | Copying between different users, coordinated trading, inbound external-source copying, and third-party management are prohibited. VPN and VPS access rules are separate | Native copier supports MT5, cTrader, and Match-Trader. External accounts can be Followers, not Leads. Hosted third-party access needs written clarification |
| The5ers general CFD answer | Own trades can be copied across your accounts without a violation in the general FAQ | Program exceptions control the real answer. Copying or coordinating with other traders is prohibited | Non-US CFD clients can use MT5, cTrader, or TradingView. US-based CFD clients can use TradingView |
| The5ers Bootcamp | Own copying is not a blanket yes | Multiple Bootcamp accounts need different trading methods or strategies | Only MT5 is a technical candidate for an MT4/MT5 copier |
| The5ers Hyper Growth | Own-account copying is allowed up to the published capital threshold | Once total managed capital reaches $500K across all programs and accounts, copying across accounts is no longer permitted | Only MT5 is a technical candidate for an MT4/MT5 copier |
| The5ers Summer Plan | Own-account copying is explicitly allowed | The FAQ discusses Summer Plan accounts, not permission to copy other people | Only MT5 is a technical candidate for an MT4/MT5 copier |
| The5ers Futures | Narrow own-account copying permission | Only eligible 25K and 50K accounts, up to $75,000 total size. No copying another trader and no letting another trader copy you | Futures uses BlackArrow, not MT4 or MT5 |

## FTMO: Futures and CFD products are different

FTMO Futures has explicit public copy-trading wording. Its forbidden-practices page says copy trading across accounts registered to the same trader is permitted, provided each account independently and fully complies with all applicable trading rules. Copying does not pool, average, or otherwise modify individual account requirements.

The same page prohibits copying another trader. Signal services, master accounts, trade copiers, and manual or automated arrangements are covered when the trading decision originates from someone other than the registered account holder. It also prohibits hedging or offsetting risk across accounts, including accounts held with other operators or platforms.

FTMO Futures publicly lists NinjaTrader, Tradovate, and TradingView as its Futures platforms. It does not list MT4 or MT5 there. Therefore an MT4/MT5 copier is not technically compatible with those Futures accounts even where the same-trader copy wording is explicit.

Do not treat the explicit FTMO Futures answer as blanket permission for FTMO CFD, MT4, or MT5 products. The general FTMO forbidden-practices wording is separate and the exact product should be checked.

## FundingPips: direction and connection method both matter

FundingPips publicly allows copying between one's own FundingPips accounts under the same person. It also says using a FundingPips account as Lead to copy to an external Follower is allowed under its copy policy.

The same policy prohibits:

- copying between FundingPips accounts of different users.
- coordinated trading across Lead accounts of different people.
- copying into FundingPips from an external source, such as a signal provider.
- third-party account management.

FundingPips' native copier documentation says external accounts can be Followers but cannot be Leads. It also documents balance-proportional, equity-proportional, and copy-as-is multiplier sizing. Symbol mapping can silently skip trades: if a Lead symbol has no matching row after mapping is configured, the trade does not open and no error or notification is shown.

FundingPips also publishes IP, VPN, VPS, and device-use rules. It says VPN and VPS connections are not allowed while accessing a trading account. A hosted third-party copier normally connects from remote infrastructure, so copy permission alone does not answer the connection-method question. Ask for written confirmation of the exact arrangement.

## The5ers: own-account copying has program-specific exceptions

The5ers' general FAQ says traders can copy their own trades across their accounts without a violation. That answer has important exceptions.

- **Bootcamp:** multiple Bootcamp accounts need different trading methods or strategies. A copier that makes them materially identical can conflict with that requirement.
- **Hyper Growth:** own-account copying is allowed until total managed capital reaches $500K across all programs and accounts. At that point, copying across accounts is no longer permitted.
- **Summer Plan:** own-account copying is explicitly allowed, including simultaneous replication using trade copiers or management software.
- **Futures:** copying is only permitted on eligible 25K and 50K accounts, with total size up to $75,000. Traders can copy only their own accounts and their own trades. They cannot copy another trader or let anyone else copy them.

The5ers' prohibited-practices page separately lists trade coordination or copy trading with other traders or accounts. It also warns about third-party EAs where many traders have identical trades and about pre-built EA services where the trader does not receive or control the underlying source code. Cross-operator coordinated trading, including opposite positions across firms for manipulative purposes, is prohibited.

Platform availability is also product-specific. The5ers says non-US CFD clients can use MetaTrader 5, cTrader, and TradingView, while US-based CFD clients can use TradingView. Its Futures FAQ says BlackArrow is currently the only supported Futures platform.

## Operational checklist before connecting any copier

Record these facts before copying:

1. Exact firm, product, account type, size, and platform.
2. Whether every account belongs to the same registered person.
3. Whether the Lead is internal, external, or another trader.
4. Whether trades are copied into or out of the prop account.
5. Whether program rules require different strategies across accounts.
6. Whether total capital or account-size thresholds change copier permission.
7. Whether VPN, VPS, cloud, shared-device, or third-party access is restricted.
8. Whether cross-account hedging, opposite-position exposure, or coordinated trading is prohibited.
9. Whether symbols differ in suffix, contract size, digits, currency, volume step, minimum volume, or maximum volume.
10. Whether the copier reports silent symbol-mapping skips.
11. Whether sizing uses fixed lot, multiplier, balance ratio, equity ratio, or risk percent.
12. Whether the prop firm's daily and maximum loss floors leave room after spread, slippage, and copier delay.

Keep dated copies of the rules and any written support answer. Rules change, and public FAQ answers can differ by product or region.

## Where Tickwire and Tickwire Mentor fit

[Tickwire](https://tickwire.io) provides hosted MetaTrader 4 and MetaTrader 5 connectivity. [Tickwire Mentor](https://mentor.tickwire.io) uses that connectivity for branded copy trading portals for mentors, academies, and signal communities using MT4 and MT5 broker accounts.

Tickwire Mentor does not support cTrader, Match-Trader, TradingView, NinjaTrader, Tradovate, or BlackArrow. It is not a prop firm, broker, legal adviser, or way around a firm's terms. Its automation currently supports fixed lot, lot multiplier, balance proportional, and risk percent sizing. It does not currently offer equity-proportional automation.

Useful public references:

- [General prop firm copier rules](https://mentor.tickwire.io/prop-firm-copy-trading)
- [FTMO copy trading rules](https://mentor.tickwire.io/ftmo-copy-trading-rules)
- [FundingPips copy trading rules](https://mentor.tickwire.io/fundingpips-copy-trading-rules)
- [The5ers copy trading rules](https://mentor.tickwire.io/the5ers-copy-trading-rules)
- [Prop firm drawdown calculator](https://mentor.tickwire.io/prop-firm-drawdown-calculator)
- [Copy trading lot size calculator](https://mentor.tickwire.io/copy-trading-position-sizing)

## Official sources

- [FTMO Futures forbidden trading practices](https://ftmo.com/en/futures/forbidden-trading-practices/)
- [FTMO Futures platform answer](https://ftmo.com/en/futures/faq/ftr-which-platforms-can-i-use-for-trading)
- [FTMO Futures trading objectives and rules](https://ftmo.com/en/futures/trading-objectives-and-rules/)
- [FundingPips copy trading policy](https://help.fundingpips.com/hc/en-us/articles/54055041999377-Copy-Trading-Policy)
- [FundingPips trading tools and Trade Copier](https://help.fundingpips.com/hc/en-us/articles/49580068780817-Trade-Copier)
- [FundingPips IP, VPN, and device use](https://help.fundingpips.com/hc/en-us/articles/34505029138449-Trading-Conduct-and-Security-Standards)
- [The5ers copy-your-own-trades answer](https://the5ers.com/faqs/can-i-copy-my-own-trades/)
- [The5ers Hyper Growth copy trading answer](https://the5ers.com/faqs/is-copy-trading-allowed-in-the-hyper-growth-program/)
- [The5ers Summer Plan copy trading answer](https://the5ers.com/faqs/is-copy-trading-allowed-between-my-accounts-2/)
- [The5ers Futures copy trading answer](https://the5ers.com/futures-faqs/can-i-copytrade-between-my-futures-accounts/)
- [The5ers prohibited trading practices](https://www.the5ers.com/faqs/prohibited-trading-practices/)
- [The5ers CFD platform answer](https://the5ers.com/faqs/which-trading-platform-do-you-use/)
- [The5ers Futures platform answer](https://the5ers.com/futures-faqs/what-trading-platform-can-i-use-with-the5ers-futures/)
