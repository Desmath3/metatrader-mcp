# Prop firm copy trading rules matrix for MetaTrader traders

Checked against public firm documentation on 20 December 2026. Firm dashboards, written terms, and support answers are authoritative. This guide is independent educational material, not legal advice and not firm approval.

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
| FundedNext CFD Challenge | Copying between one's own FundedNext Challenge Accounts is allowed up to $300,000 combined capital, with one master account | Copying involving a FundedNext Account is prohibited. Copying between different individuals is prohibited. External cloud copier services are not allowed. A VPS-based copier is permitted only between the trader's own Challenge accounts | MT4 and MT5 are possible CFD platforms, but the cloud-copier prohibition is decisive for hosted copier access |
| FundedNext Stellar Instant | Copying is allowed only within Stellar Instant Accounts owned by the same individual | Copying across accounts belonging to different individuals is prohibited. Maximum active allocation is $20,000 and account merging is not allowed | MT4 or MT5 may be a technical candidate only after the exact platform, add-on, and connection method are verified |
| FundedNext Futures | Own-trade copying within FundedNext is allowed, and copying between FundedNext and other prop firms can be allowed when all accounts are same-owner and exact-name verification matches | Group trading, signal services, coordination, and copying another person's account remain prohibited | Futures uses Tradovate, NinjaTrader, or TradingView, not MT4 or MT5 |
| E8 Markets | Public wording is comparatively permissive for same-owner copying across SimFi Challenge, SimFi Performance, and personal accounts | Team copying, signal services, copying other people, cross-account hedging, multiple profiles, and allocation abuse remain prohibited. Broad tool permission should still be verified for hosted access | Only non-US Classic Markets on MT5 is a possible MT4/MT5 copier candidate. TradeLocker, Match Trader, cTrader, and E8 Terminal are outside MT4/MT5 scope |
| AquaFunded | Public wording allows copying between AquaFunded accounts, between funded and evaluation accounts in either direction, and between AquaFunded and external accounts when the personal accounts are legally bound to the account holder | Allocation, merger, strategy, and trading-rule limits still apply. Hosted cloud access is not explicitly analyzed in the public copy answer | MT5 is the only possible MT4/MT5 copier candidate. AquaFunded publicly lists MatchTrader, TradeLocker, MT5, and cTrader, not MT4 |
| FXIFY | Public wording allows copying between FXIFY accounts and from FXIFY accounts to other accounts in some setups | Instant Funding LITE and Instant Funding exclude copy trading. Inbound copying requires approval and a 30-day named statement. 2 Phase PRO cannot copy inbound but can be master. Copying a third party violates terms | Only non-US MT5 is a clear possible MT4/MT5 copier candidate. TradingView and DXtrade are outside MT4/MT5 scope. MT4 wording is inconsistent and must be verified |
| Blue Guardian | Copying is publicly allowed only between accounts the trader legally owns. Futures wording explicitly allows third-party copier software for same-owner copying | Copying other traders, signal providers, trade groups, coordinated trading, and cross-account hedging are prohibited. CID device linkage, credential rules, and automation restrictions can make hosted cloud access uncertain | Only non-US CFD on MT5 is a possible MT4/MT5 copier candidate. Match Trader, US CFD, NinjaTrader, and Tradovate Futures are outside that fit |
| Alpha Capital | Approved same-owner copying is permitted. External masters require ownership evidence, and Alpha-to-Alpha copying requires master and slave account numbers before copying | Copying groups or fellow traders is prohibited as group trading. Alpha Direct and Swap-free accounts are excluded. VPS use requires a static dedicated IP and prior notice | Only eligible non-US MT5 accounts are possible MT4/MT5 copier candidates. Copying is not possible on or from cTrader, DXtrade, or TradeLocker. US residents have no clear MT5 copier fit |
| Goat Funded Trader | Manual own-account copying and the native GOAT Trade Copier are allowed between Goat evaluation and funded accounts in any direction | External accounts, other traders, signal providers, groups, third-party copiers, copy tools, and copier EAs are prohibited. Hosted, VPS, remote, or third-party cloud copiers are prohibited except the native copier | No third-party MT4/MT5 copier fit despite MT5 support. The native GOAT copier works across MT5, Match-Trader, and TradeLocker |
| Maven Trading | Manual copying of the trader's own trades across the trader's own accounts is allowed, including manually repeated trades at other prop firms | Copying another individual is prohibited. Copier software, bots, EAs, and automated copying tools are prohibited even after a manual master trade. Opposite positions across accounts are prohibited as hedging | No third-party MT4/MT5 copier fit despite MT5 support. Maven requires manual execution on MT5 or Match Trader, and Match Trader is outside that fit |
| FundingTraders | Copy software is allowed between own FundingTraders Pro accounts and from own external broker or firm accounts into FundingTraders Pro | Copying accounts owned by other traders and sharing signals are prohibited. Coordinated or mirrored trading across different owners is prohibited. EA permission is narrower than copier permission | MT5 is a possible MT4/MT5 copier candidate. TradeLocker is not supported |
| BrightFunded | Copying is permissible across BrightFunded, evaluation-firm, and retail-brokerage accounts when every account is held by the same person | Copying relatives, friends, customers, other traders, signal groups, or managed accounts is prohibited. Similarity detection can trigger manual review. Third-party copier compatibility is not guaranteed | Eligible non-US and non-UAE MT5 is a possible MT4/MT5 copier candidate. DXTrade and cTrader are outside MT4/MT5 scope. MT5 is unavailable in the US or UAE |
| FunderPro | General rules permit copy trading tools or signal mirroring only between accounts personally owned by the same trader | Copying other users, external signal services, and trader copying networks is prohibited. Instant rules separately prohibit replication across multiple accounts | MT5 is a possible MT4/MT5 copier candidate. cTrader and TradeLocker are outside MT4/MT5 scope, and MT5 services are not intended for US citizens or residents |
| Audacity Capital | Copy trading is allowed between own Audacity accounts, and copying from an external account is allowed only when that account belongs to the trader | Third-party copying and third-party account management are prohibited. Public EA wording is ownership-based and narrow | MT5 is a possible MT4/MT5 copier candidate. DXtrade is outside MT4/MT5 scope, and US residents are directed toward DXTrade where permitted |
| Blueberry Funded | Copy trading is permitted only between accounts the trader owns, including across platforms. Common copier tools are expressly described as workable for that use | Copying another trader, signal services, third-party management, and accounts the trader does not own are prohibited. The United States is listed as restricted from purchasing an evaluation | MT5 is a possible MT4/MT5 copier candidate only where the trader is eligible. TraderLocker is outside MT4/MT5 scope |
| Funded Trading Plus | Copy trading is permitted between the trader's own accounts, and the copy rule names copy software such as Traders Connect as software traders use | Copying another trader or letting another trader copy you is prohibited. Overlapping same-market, same-direction trades across different owners may be flagged. EA wording says an EA may not copy trade across FT+ accounts, while allocation wording separately says accounts must be traded separately before cross-referencing copy permission | MT5 is a possible MT4/MT5 copier candidate outside the US. Match Trader is outside MT4/MT5 scope, and MT5 is not available in the US |
| For Traders | Copy-trading software is allowed between the trader's own accounts. External personal or other-firm accounts can be followers only when the For Traders account is the master | Copying into For Traders from an external account, another person, or signals is forbidden. Group trading, cross-account hedging, fully automated bots, and trades closed in under five seconds are prohibited | MT5 is a possible MT4/MT5 copier candidate only outside the USA. TradeLocker, the 24/7 terminal, MT4, and cTrader are outside that fit |
| City Traders Imperium | Copying is allowed when the CTI account is the master, including copying to personal broker accounts, other prop firm accounts, or multiple CTI accounts | Copying into CTI from other prop firms or personal accounts is prohibited. VPS copy trading needs preapproval, no VPN or IP masking, and possible Remote Desktop login evidence | MT5 is a possible MT4/MT5 copier candidate only outside the USA. Match-Trader is the US route and is outside MT4/MT5 copier scope |
| Hola Prime | Same-owner copying is allowed. Challenge copying is broad, funded copying is limited to one master plus one copier, and third-party copiers are allowed on supported platforms | Copying from other prop firms into Hola Prime, copying different people, signals, or external masters is prohibited. The lead account must have the lowest maximum position size. VPS use is narrower than copier permission | MT5 is a possible MT4/MT5 copier candidate only for eligible non-US traders. Match-Trader, TradeLocker, and cTrader are outside that fit |
| RZR Funded | Copying is allowed between the trader's own RZR Funded Challenge Accounts within a $400,000 combined capital cap. The merge answer expressly says multiple accounts can be managed with a trade copier when compliant | Copying friends, family, third-party traders, account managers, and challenge-passing services is prohibited. Instant accounts are manual only. Shared or masked device IDs, IP addresses, VPNs, proxies, and virtual machines can be enforcement evidence | MT5 is a possible MT4/MT5 copier candidate for eligible non-US Challenge setups. The public copy answer names Challenge Accounts rather than every product stage |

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

## FundedNext: CFD, Stellar Instant, and Futures are different rulebooks

FundedNext does not have one copier answer. CFD Challenge accounts, Stellar Instant accounts, and FundedNext Futures use different public boundaries.

For CFD Challenge accounts, FundedNext publicly allows copy trading between multiple Challenge Accounts owned by the same individual when total combined capital does not exceed $300,000. One account must be clearly designated as the master account. Copy trading involving a FundedNext Account and any other FundedNext Account or Challenge Account is prohibited, whether the accounts belong to the same individual or another entity. Copy trading between accounts owned by different individuals is also prohibited.

The same CFD article says external cloud-based copy trading services such as Social Trader Tools, Traders Connect, or Duplikum are not allowed. It says a VPS-based trade copier is permitted only between the trader's own FundedNext Challenge Accounts. The separate VPN/VPS article adds its own constraints: VPS usage is not permitted on account sizes of $50,000 and above, VPS usage for manual trading is prohibited, sharing a VPS connection is prohibited, and accounts below $50,000 can use a VPS only under the published usage conditions. Those rules should be read together rather than treating one sentence as blanket approval.

Stellar Instant has a narrower product exception. Its account guide says copy trading is allowed only within Stellar Instant Accounts owned by the same individual. Copying across accounts belonging to different individuals is prohibited. Stellar Instant also has a $20,000 maximum active allocation and does not allow account merging.

FundedNext Futures uses a separate policy. It allows traders to copy their own trades between their own FundedNext Accounts. It also says copying between FundedNext and other prop firms can be allowed when the trader owns all accounts involved and FundedNext can verify that every account is registered under the exact same name. It permits copy tools for that own-trade use, including Tradovate copy functionality, NinjaTrader modules such as Replikanto, and third-party platforms. Group trading, coordinated trading, signal services, and copying another person's account remain prohibited.

Do not transfer the CFD cloud-copier prohibition into Futures, and do not transfer the Futures third-party-tool permission into CFD accounts. Product classification comes before software selection.

Platform fit is also separate. FundedNext's CFD platform answer names MetaTrader 4, MetaTrader 5, Match-Trader, and cTrader, with TradingView currently supported for analysis rather than execution. FundedNext Futures names Tradovate, NinjaTrader, and TradingView. An MT4/MT5 copier cannot connect to the Futures platform set, and MT4/MT5 technical compatibility does not override the CFD cloud-copier restriction.

## The5ers: own-account copying has program-specific exceptions

The5ers' general FAQ says traders can copy their own trades across their accounts without a violation. That answer has important exceptions.

- **Bootcamp:** multiple Bootcamp accounts need different trading methods or strategies. A copier that makes them materially identical can conflict with that requirement.
- **Hyper Growth:** own-account copying is allowed until total managed capital reaches $500K across all programs and accounts. At that point, copying across accounts is no longer permitted.
- **Summer Plan:** own-account copying is explicitly allowed, including simultaneous replication using trade copiers or management software.
- **Futures:** copying is only permitted on eligible 25K and 50K accounts, with total size up to $75,000. Traders can copy only their own accounts and their own trades. They cannot copy another trader or let anyone else copy them.

The5ers' prohibited-practices page separately lists trade coordination or copy trading with other traders or accounts. It also warns about third-party EAs where many traders have identical trades and about pre-built EA services where the trader does not receive or control the underlying source code. Cross-operator coordinated trading, including opposite positions across firms for manipulative purposes, is prohibited.

Platform availability is also product-specific. The5ers says non-US CFD clients can use MetaTrader 5, cTrader, and TradingView, while US-based CFD clients can use TradingView. Its Futures FAQ says BlackArrow is currently the only supported Futures platform.


## E8 Markets: broad same-owner wording still has hard boundaries

E8 Markets publicly says copy trading can be allowed across SimFi Challenge accounts, SimFi Performance accounts, and personal accounts belonging to the same trader. It also says traders can use trade copying tools or software.

That is broader than many prop firm answers, but it is not unlimited. Team trading, signal services, copying other people, cross-account hedging, multiple profiles, and allocation abuse remain prohibited. Allocation can also apply at household level, and multiple E8X Profiles must not be used to bypass allocation rules.

Platform and region decide technical fit. E8's platform table makes MT5 available only for Classic Markets outside the United States. TradeLocker, Match Trader, cTrader, and E8 Terminal are outside the MT4/MT5 copier scope. Broad tool permission is not the same as written approval of every hosted cloud connection method.

## AquaFunded: direction is broad, but ownership and allocation still control scale

AquaFunded publicly says copy trading is allowed between AquaFunded accounts, between funded and evaluation accounts in either direction, and between AquaFunded and external accounts when the personal accounts are legally bound to the account holder. A separate official answer says trade copiers are permitted when managing the trader's own AquaFunded accounts, subject to all trading rules.

That is broad, but it should not be read as permission to copy a friend, customer, signal provider, challenge-passing service, or mentor. The ownership phrase is the hard boundary. Allocation and merger rules also matter: eligible funded accounts can merge up to the published $400,000 maximum active funded allocation, while Instant Funding accounts cannot merge.

AquaFunded publicly lists MatchTrader, TradeLocker, MetaTrader 5, and cTrader. It does not list MetaTrader 4 in the platform answer. MT5 is therefore the only possible MT4/MT5 copier candidate. The public copy answer does not explicitly analyze hosted cloud access, so the exact connection method should still be confirmed in writing.

## FXIFY: direction, program, approval, and region all change the answer

FXIFY publicly says copying between FXIFY accounts and from FXIFY accounts to other accounts is allowed in some setups. The same public answer has major exceptions. Copy trading is not allowed on Instant Funding LITE or Instant Funding accounts. Copying from a third party violates the terms.

Inbound copying is separate. FXIFY says copying into an FXIFY account requires approval and a 30-day trading statement clearly showing the trader's name. The 2 Phase PRO answer is asymmetric: the account cannot copy from another account, but it can be the Master account. The 3 Phase account answer says copy trading is allowed with prior approval.

FXIFY's platform answer lists TradingView, MetaTrader 5, and DXtrade, and says MetaTrader is unavailable to US clients. Other public wording around Platform 4 is inconsistent enough that MT4 should be verified in the exact product and checkout rather than assumed. Only non-US MT5 is a clear possible MT4/MT5 copier candidate, and technical compatibility does not override program or approval rules.

## Blue Guardian: ownership is clear, but CID and platform separation are decisive

Blue Guardian publicly frames copy trading around legal ownership. Copying is allowed only between accounts the trader legally owns. Copying other traders, signal providers, or trade groups is prohibited, as are coordinated trading and cross-account hedging.

The Futures wording is unusually explicit: third-party copier software may be used for same-owner copying. That does not transfer automatically to CFD accounts, and it does not eliminate device, credential, or automation restrictions. Blue Guardian's CID device linkage and account-access rules mean a shared hosted copier should not be assumed compliant without written confirmation.

Platform fit is narrow. New CFD accounts may use MT5 or Match Trader, while US clients are limited to Match Trader. Futures uses NinjaTrader or Tradovate. Only a non-US Blue Guardian CFD account on MT5 is a possible MT4/MT5 copier candidate, and technical compatibility does not settle cloud-access permission.

## Alpha Capital: approval, MT5, static IP, and US status are the decisive checks

Alpha Capital publicly permits approved same-owner copying, but the workflow is evidence-led. External masters require ownership evidence. Alpha-to-Alpha copying requires master and slave account numbers before copying begins. Only one account can serve as master at a time.

The platform boundary is unusually strict. Alpha says copy trading is not available on or from cTrader, DXtrade, or TradeLocker. Alpha Direct and Swap-free accounts are excluded. US residents can use DXtrade and TradeLocker only, so they have no clear MT5 copier fit.

A VPN or VPS must use a static dedicated IP address and be disclosed to support before use. Shared hosted copier infrastructure should not be assumed compliant. EA pre-approval is also a separate question from copier approval, and fully automated systems that execute trades independently are prohibited.

## Goat Funded Trader: native copier yes, third-party copier no

Goat Funded Trader publicly allows manual copying of a trader's own trades and use of the native GOAT Trade Copier between Goat evaluation and funded accounts in any direction. The native copier works across MetaTrader 5, Match-Trader, and TradeLocker, with published sizing modes including equity-to-equity, lot multiplier, risk multiplier, fixed lot, fixed percent risk, and fixed risk amount.

External accounts are different. Goat's copy trading answer prohibits copying external accounts even when the trader owns them, and it prohibits copying other traders, signal providers, groups, third-party copiers, copy tools, and copier EAs. This is not a broad same-owner external-account model.

Hosting rules are also unusually strict. Goat says hosted, VPS, remote, or third-party cloud copiers are prohibited, with the native GOAT copier as the explicit exception. MT5 platform support therefore does not create a third-party MT4/MT5 copier fit.

## Maven Trading: manual copying yes, automation no

Maven Trading publicly allows manual copying of a trader's own trades across the trader's own accounts, including manually repeated trades at other prop firms. It also says manually setting limit orders that trigger simultaneously across multiple accounts is permitted.

That manual permission does not extend to software. Maven prohibits copier software, bots, EAs, and automated copying tools across platforms and account types, even after a manual master trade. Copying another individual is prohibited, and opposite positions across accounts are prohibited as hedging.

Maven offers MT5 and Match Trader. MT5 is technically compatible with MT4/MT5 copier connectivity in isolation, but Maven's manual-only rule means there is no honest third-party automated copier fit. Match Trader is outside MT4/MT5 copier scope.

## FundingTraders: copier software yes, but ownership and program scope matter

FundingTraders publicly allows copy trading software between a trader's own FundingTraders Pro accounts. Its public answer also allows copying from the trader's own external broker or firm accounts into a FundingTraders Pro account. That is broader than firms whose permission is limited to internal accounts only.

The same public guidance prohibits copying accounts owned by other traders, sharing signals, coordinated trading, and mirrored trading across different owners. It also treats EA permission as narrower than copier permission, so an automated system should not be inferred from copier permission alone.

FundingTraders lists MT5 and TradeLocker. Only MT5 is a possible MT4/MT5 copier candidate. VPNs, VPSs, and proxies are allowed but monitored. Static-IP VPS use is recommended, and AI-generated automation does not reduce trader responsibility.

## BrightFunded: broad same-owner permission, with detection and compatibility limits

BrightFunded publicly permits copying across BrightFunded accounts, evaluation-firm accounts, and retail-brokerage accounts when every account is held by the same person. That is one of the broader same-owner answers in the matrix.

The permission does not extend to relatives, friends, customers, other traders, signal groups, or managed accounts. BrightFunded publicly describes similarity detection and manual review. It also warns that third-party copier compatibility is not guaranteed.

BrightFunded lists DXTrade, cTrader, and MT5. Only eligible non-US and non-UAE MT5 accounts are possible MT4/MT5 copier candidates. VPN or VPS use is allowed only for the account owner, and cross-account hedging is prohibited.

## FunderPro: positive same-owner permission with an Instant-program caution

FunderPro publicly permits copy trading only between accounts the trader personally owns. Its answer expressly includes copy trading tools or signal mirroring from one of the trader's challenges to another when both accounts are under the same name and ownership.

Copying other users, external signal services, and trader copying networks is prohibited. The Instant program violation rules separately list replicating trades across multiple accounts as prohibited abuse. That wording is not fully reconciled with the general own-account copy answer, so Instant accounts need written verification before automation.

FunderPro offers MT5, cTrader, and TradeLocker. Only MT5 is a possible MT4/MT5 copier candidate. VPN and VPS use is permitted within jurisdictional limits. EA ownership, allocation caps, regional restrictions, and cross-account hedging rules remain separate.

## Audacity Capital: own-account copying yes, but hosted automation needs verification

Audacity Capital publicly allows copy trading between a trader's own Audacity accounts. Copying from an external account is allowed only when that external account belongs to the trader. Third-party copying and third-party account management are prohibited.

The automation and server rules are separate. Audacity says only personally developed EAs are permitted, VPN use is generally prohibited, and VPS use is permitted for EAs when it does not create server abuse. A hosted copier should not be assumed compliant merely because own-account copying is allowed.

MT5 is the only possible MT4/MT5 copier candidate. DXtrade is outside that scope. US residents are directed toward DXTrade where permitted, so they have no clear MT5 copier fit. Automation is also prohibited in the free competition.

## Blueberry Funded: explicit same-owner copier tools, with strict IP and EA boundaries

Blueberry Funded publicly says copy trading is permitted only between accounts the trader owns, including across platforms. Its answer expressly names common copy trading tools as workable for that use, including Traders Connect, Duplikum, Social Trader Tools, and CopyFx. Copying another trader, signal services, third-party management, and accounts the trader does not own are prohibited.

The same answer says trade decisions must still be the trader's own. Blueberry does not endorse, support, or troubleshoot copy trading software, and a copier-caused breach remains the trader's responsibility. Synthetic instruments exist only on synthetic accounts, so copying them elsewhere can fail.

MT5 is the only possible MT4/MT5 copier candidate. TraderLocker is outside that scope. VPN or VPS use requires a static IP address, household and device rules are strict, and proprietary EA consent is a separate requirement. Blueberry's restricted-country page lists the United States among countries restricted from purchasing an evaluation, so US traders should not treat the positive copier wording as an available route without direct current confirmation. Public wording is not equally clear about synthetic-account EA treatment after the October 2026 rule change, so exact synthetic setups need written verification.

## Funded Trading Plus: positive copier wording, but EA and allocation wording conflict

Funded Trading Plus publicly says copy trading is permitted provided it is between the trader's own accounts only. Copying another trader's trades, or allowing another trader to copy yours, is strictly prohibited. The same copy answer says traders with multiple accounts of their own are welcome to manage them together and names copy trading software such as Traders Connect as software traders use.

The EA answer is narrower. It says group copy trading across multiple users and hedging across accounts are not permitted, and that the trader is not permitted to use an EA to copy trade or hedge across one or more FT+ accounts. The allocation answer adds more uncertainty by saying accounts must be traded separately and must not have copy trading or hedging across accounts, then immediately says copy trading is allowed and cross-references the copy article. That conflict should be resolved in writing before automation.

MT5 is the only possible MT4/MT5 copier candidate. Match Trader is outside that scope. Funded Trading Plus says MT5 is not available in the US, so regional platform access is a separate hard gate. Hosted cloud or VPS access is not explicitly analyzed in the public copy answer, so the exact connection method also needs verification.

## For Traders: copier software is allowed only in the master-to-follower direction

For Traders publicly allows copy-trading software between a trader's own accounts. The direction rule is the decisive detail. External personal or other-firm accounts can be followers when the For Traders account is the master. Copying into a For Traders account from an external account, another person's account, or signals is forbidden.

The forbidden-practices wording separately prohibits group trading, signal trading, cross-account hedging, fully automated bots, and trades closed in under five seconds. Copier permission therefore does not mean unrestricted automation. VPN and VPS use is broadly allowed in the public travel answer, but ownership, restricted-country, and platform rules still apply.

MT5 is the only possible MT4/MT5 copier candidate and only outside the USA. TradeLocker, the 24/7 terminal, MT4, and cTrader are outside that fit. US access uses non-MT5 platform routes, so US traders should not treat the positive copier wording as an MT5 copier fit.

## City Traders Imperium: CTI must be the master, and VPS copying needs preapproval

City Traders Imperium publicly allows copy trading when the CTI account is the master. Permitted follower destinations include personal broker accounts, other prop firm accounts, and multiple CTI accounts. Copying into CTI from other prop firms or personal accounts is prohibited. Copying other traders, signal services, outsourced trading, and shared EAs are also prohibited.

The infrastructure rule is unusually specific. VPS copy trading needs preapproval, no VPN or IP masking, and possible Remote Desktop login evidence. Manual VPS trading needs explicit approval. Device, household, travel, EA, and cross-account hedging rules are strict.

MT5 is a possible MT4/MT5 copier candidate only outside the USA. Match-Trader is the US route and is outside MT4/MT5 copier scope. A trader should therefore verify region, direction, VPS approval, and product rules before connecting any hosted copier.

## Hola Prime: explicit copier permission, but funded copying and VPS use are narrow

Hola Prime publicly defines copy trading broadly, including automatic or systematic replication through a trade copier, EA, API, third-party software, or another method. Same-owner copying is allowed. Challenge-to-Challenge copying has no numerical restriction when every participating account belongs to the same individual.

Funded copying is much narrower. The public answer limits it to one master account and one copier account, both registered to and owned by the same individual. The lead account must have the lowest maximum position size. Copying from other prop firms into Hola Prime, copying different people, signals, or external masters is prohibited.

The rulebook says third-party copiers are allowed on supported platforms, while Hola Prime does not support external tools and leaves copier or platform issues with the trader. VPS permission is narrower than copier permission: it applies only to trade-taking EAs, requires a static dedicated IP, prohibits manual VPS trading, and is prohibited on 2-Step Fly accounts. MT5 is a possible MT4/MT5 copier candidate only for eligible non-US traders.

## RZR Funded: explicit trade copier evidence for same-owner Challenge accounts

RZR Funded publicly says traders may copy trade between their own RZR Funded Challenge Accounts. Total combined capital across linked accounts must not exceed $400,000, every account must belong to the trader, and copying between different individuals is strictly prohibited.

The account-merging answer is unusually direct about software. It says traders may manage multiple accounts using a trade copier when the activity remains compliant with the copy trading policy. That is stronger evidence than a general own-account copying answer, but it still does not make every product or connection method compliant.

Instant accounts are manual only, and EAs, bots, and automated trading are prohibited there. RZR's terms also treat shared, masked, or linked device identifiers, IP addresses, VPNs, proxies, virtual machines, or similar technical means as possible evidence of common ownership, control, or coordinated activity. MT5 is a possible MT4/MT5 copier candidate only for eligible non-US Challenge setups.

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
- [Prop firm copy trading rules comparison](https://mentor.tickwire.io/prop-firm-copy-trading-rules-comparison)
- [Futures prop firm copy trading rules comparison](https://mentor.tickwire.io/futures-prop-firm-copy-trading-rules)
- [Machine-readable futures copier rules dataset](https://mentor.tickwire.io/futures-prop-firm-copy-trading-rules.json)
- [Prop firms that allow MT5 copy trading](https://mentor.tickwire.io/prop-firms-that-allow-mt5-copy-trading)
- [MT5 prop firms for US traders](https://mentor.tickwire.io/mt5-prop-firms-us-traders)
- [Prop firm trade copier guide](https://mentor.tickwire.io/prop-firm-trade-copier)
- [FTMO copy trading rules](https://mentor.tickwire.io/ftmo-copy-trading-rules)
- [FundingPips copy trading rules](https://mentor.tickwire.io/fundingpips-copy-trading-rules)
- [The5ers copy trading rules](https://mentor.tickwire.io/the5ers-copy-trading-rules)
- [FundedNext copy trading rules](https://mentor.tickwire.io/fundednext-copy-trading-rules)
- [E8 Markets copy trading rules](https://mentor.tickwire.io/e8-markets-copy-trading-rules)
- [AquaFunded copy trading rules](https://mentor.tickwire.io/aquafunded-copy-trading-rules)
- [FXIFY copy trading rules](https://mentor.tickwire.io/fxify-copy-trading-rules)
- [Blue Guardian copy trading rules](https://mentor.tickwire.io/blue-guardian-copy-trading-rules)
- [Alpha Capital copy trading rules](https://mentor.tickwire.io/alpha-capital-copy-trading-rules)
- [Goat Funded Trader copy trading rules](https://mentor.tickwire.io/goat-funded-trader-copy-trading-rules)
- [Maven Trading copy trading rules](https://mentor.tickwire.io/maven-trading-copy-trading-rules)
- [FundingTraders copy trading rules](https://mentor.tickwire.io/fundingtraders-copy-trading-rules)
- [BrightFunded copy trading rules](https://mentor.tickwire.io/brightfunded-copy-trading-rules)
- [FunderPro copy trading rules](https://mentor.tickwire.io/funderpro-copy-trading-rules)
- [Audacity Capital copy trading rules](https://mentor.tickwire.io/audacity-capital-copy-trading-rules)
- [Blueberry Funded copy trading rules](https://mentor.tickwire.io/blueberry-funded-copy-trading-rules)
- [Funded Trading Plus copy trading rules](https://mentor.tickwire.io/funded-trading-plus-copy-trading-rules)
- [For Traders copy trading rules](https://mentor.tickwire.io/for-traders-copy-trading-rules)
- [City Traders Imperium copy trading rules](https://mentor.tickwire.io/city-traders-imperium-copy-trading-rules)
- [Hola Prime copy trading rules](https://mentor.tickwire.io/hola-prime-copy-trading-rules)
- [RZR Funded copy trading rules](https://mentor.tickwire.io/rzr-funded-copy-trading-rules)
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
- [FundedNext copy trading rule](https://help.fundednext.com/en/articles/8019805-what-is-the-copy-trading-rule-at-fundednext)
- [FundedNext VPN and VPS answer](https://help.fundednext.com/en/articles/8223809-can-i-use-a-vpn-or-vps)
- [FundedNext CFD platform answer](https://help.fundednext.com/en/articles/8019808-which-platforms-can-i-use-for-trading-at-fundednext)
- [FundedNext Stellar Instant account guide](https://help.fundednext.com/en/articles/17253243-stellar-instant-account)
- [FundedNext Futures copy and group trading policy](https://helpfutures.fundednext.com/en/articles/17230319-what-is-copy-group-trading-policy-at-fundednext-futures)
- [FundedNext Futures platform answer](https://helpfutures.fundednext.com/en/articles/17225732-what-trading-platforms-does-fundednext-futures-offer)
- [E8 copy trading and team trading answer](https://help.e8markets.com/en/articles/9453469-can-i-copy-trades-or-trade-as-a-team)
- [E8 trading policies and prohibited strategies](https://help.e8markets.com/en/articles/6929927-trading-policies-and-prohibited-trading-strategies)
- [E8 account allocation answer](https://help.e8markets.com/en/articles/5515039-how-many-accounts-can-i-apply-for-at-once)
- [E8 platform answer](https://help.e8markets.com/en/articles/9799834-available-trading-platforms)
- [AquaFunded copy trading answer](https://help.aquafunded.com/en/articles/11877755-is-copy-trading-allowed)
- [AquaFunded EA and trade copier answer](https://help.aquafunded.com/en/articles/11831659-are-eas-trade-copiers-allowed)
- [AquaFunded account count and allocation answer](https://help.aquafunded.com/en/articles/9251037-how-many-accounts-can-i-trade)
- [AquaFunded platform answer](https://help.aquafunded.com/en/articles/9250960-what-platforms-are-available)
- [AquaFunded other trading rules](https://help.aquafunded.com/en/articles/11831701-other-rules)
- [FXIFY copy trading answer](https://fxify.com/faqs/all-faqs/is-copy-trading-allowed/)
- [FXIFY 2 Phase PRO copy answer](https://fxify.com/faqs/all-faqs/two-phase-pro/2-phase-pro-can-i-copy-trade-from-my-other-fxify-accounts-or-external-accounts/)
- [FXIFY 3 Phase account answer](https://intercom.help/fxify/en/articles/14835023-the-3-phase-account)
- [FXIFY platform answer](https://fxify.com/faqs/all-faqs/what-platforms-can-i-use-to-trade-on/)
- [Blue Guardian account rules, ownership, devices, and fair use](https://blueguardian.com/faq/articles/18426721-account-rules-ownership-devices-and-fair-use)
- [Blue Guardian prohibited trading strategies](https://blueguardian.com/faq/articles/18426719-prohibited-trading-strategies)
- [Blue Guardian trading platforms](https://blueguardian.com/faq/articles/18426740-trading-platforms)
- [Alpha Capital copy trading answer](https://help.alphacapitalgroup.uk/en/articles/8786973-is-copy-trading-allowed)
- [Alpha Capital platform answer](https://help.alphacapitalgroup.uk/en/articles/6933883-what-trading-platforms-are-available-for-use)
- [Alpha Capital IP, VPN, and VPS answer](https://help.alphacapitalgroup.uk/en/articles/8420522-what-is-the-ip-rule-are-vpns-and-vpss-allowed)
- [Alpha Capital EA answer](https://help.alphacapitalgroup.uk/en/articles/6934236-can-i-use-an-expert-advisor-ea)
- [GOAT Trade Copier rules and cost](https://help.goatfundedtrader.com/en/articles/17594664-goat-trade-copier-how-it-works-and-what-it-costs)
- [Goat copy trading and signals](https://help.goatfundedtrader.com/en/articles/15945071-copy-trading-and-signals)
- [Goat Expert Advisor rules](https://help.goatfundedtrader.com/en/articles/10749630-can-i-use-expert-advisors-eas)
- [Goat VPN, VPS, proxy, and hosting answer](https://help.goatfundedtrader.com/en/articles/17362726-can-i-use-a-vpn-vps-proxy-or-any-other-hosting-service-while-trading)
- [Goat IP address and account access policy](https://help.goatfundedtrader.com/en/articles/10742103-ip-address-and-account-access-policy)
- [Maven copier software answer](https://maventrading.crisp.help/en/article/is-copy-trading-between-accounts-allowed-and-can-traders-use-trade-copier-software-or-expert-advisors-oqnax0/)
- [Maven FAQ and trading rules](https://maventrading.com/faqs)
- [FundingTraders trading guidelines](https://fundingtraders.com/help/en/articles/12838492-general-trading-guidelines)
- [FundingTraders platform login guide](https://fundingtraders.com/help/en/articles/12283589-trading-platforms-login-guide)
- [FundingTraders 2-Step account guide](https://fundingtraders.com/help/en/articles/17589312-2-step-day-swing)
- [BrightFunded copy trading answer](https://help.brightfunded.com/en/articles/9241709-is-copy-trading-allowed)
- [BrightFunded platform answer](https://help.brightfunded.com/en/articles/10855521-what-trading-platform-does-brightfunded-offer)
- [BrightFunded VPN and VPS answer](https://help.brightfunded.com/en/articles/9436443-is-it-permitted-to-use-a-vpn-vps-at-brightfunded)
- [BrightFunded evaluation rules](https://help.brightfunded.com/en/articles/18457132-what-are-the-current-rules-for-the-evaluation-process)
- [FunderPro copy trading answer](https://support.funderpro.com/en/articles/378022-is-copy-trading-allowed)
- [FunderPro VPN and VPS answer](https://support.funderpro.com/en/articles/378005-are-vpn-and-vps-allowed)
- [FunderPro platform page](https://funderpro.com/trading-platforms/)
- [FunderPro Instant violations](https://support.funderpro.com/en/articles/527863-instant-trading-rule-violations-prohibited-behavior)
- [Audacity Capital trading guidelines](https://audacity.capital/knowledge-center/trading-guidelines/)
- [Audacity Capital funded trader program](https://audacity.capital/funded-trader-program/)
- [Blueberry copy trading answer](https://help.blueberryfunded.com/en/articles/9550602-am-i-allowed-to-copy-trade)
- [Blueberry platform downloads](https://help.blueberryfunded.com/en/articles/10741972-platform-downloads)
- [Blueberry VPN and VPS answer](https://help.blueberryfunded.com/en/articles/9859313-is-vpn-or-vps-allowed)
- [Blueberry restricted countries](https://help.blueberryfunded.com/en/articles/9550574-are-any-countries-restricted-from-purchasing-an-evaluation)
- [Blueberry IP rule](https://help.blueberryfunded.com/en/articles/9774387-what-is-your-ip-rule-regarding-multiple-accounts)
- [Blueberry EA answer](https://help.blueberryfunded.com/en/articles/9550892-do-you-allow-bots-and-ea-expert-advisor-trading)
- [Funded Trading Plus copy trading rules](https://help.fundedtradingplus.com/copy-trading-rules/)
- [Funded Trading Plus EA, algo, and bot answer](https://help.fundedtradingplus.com/does-your-simulated-live-environment-support-the-use-of-eas-algos-or-bots/)
- [Funded Trading Plus allocation answer](https://help.fundedtradingplus.com/amount-under-managementaumhow-many-accounts-can-i-have/)
- [Funded Trading Plus platform answer](https://help.fundedtradingplus.com/which-platforms-do-you-offer/)
- [Funded Trading Plus hedging answer](https://help.fundedtradingplus.com/do-you-permit-hedging/)
- [For Traders allowed practices](https://help.fortraders.com/en/articles/15342912-what-is-allowed-with-us)
- [For Traders forbidden practices](https://help.fortraders.com/en/articles/15343227-what-is-forbidden-with-us)
- [For Traders platform answer](https://help.fortraders.com/en/articles/8075336-what-platforms-can-i-choose-for-trading)
- [For Traders VPN and VPS answer](https://help.fortraders.com/en/articles/18622163-can-i-trade-while-travelling-or-use-a-vpn-or-vps)
- [CTI copy trading policy](https://citytradersimperium.com/helpcenter/articles/12879295-copy-trading-policy/)
- [CTI IP, VPS, VPN, and device rules](https://citytradersimperium.com/helpcenter/articles/12879311-ip-vps-vpn-max-number-of-devices-allowed-to-use/)
- [CTI platform answer](https://citytradersimperium.com/helpcenter/articles/12877932-platforms-symbols-commissions-spreads-swaps/)
- [CTI EA trading rules](https://citytradersimperium.com/ea-trading-rules/)
- [Hola Prime EA and copy trading answer](https://holaprime.com/forex/faq/trading-conditions/ea-algorithmic-copy-trading/)
- [Hola Prime platforms and trade copier rulebook](https://www.holaprime.com/rulebook/platforms-markets-execution/)
- [Hola Prime device and registration policy](https://www.holaprime.com/forex/faq/about-hola-prime/device-registration-compliance-policy/)
- [RZR Funded copy trading answer](https://help.rzrfunded.com/en/support/solutions/articles/158000470650-does-rzr-funded-allow-copy-trading-)
- [RZR Funded account merging answer](https://help.rzrfunded.com/en/support/solutions/articles/158000470653-can-i-merge-my-accounts-)
- [RZR Funded EA answer](https://help.rzrfunded.com/en/support/solutions/articles/158000470654-can-i-trade-with-an-ea-)
- [RZR Funded restricted countries](https://help.rzrfunded.com/en/support/solutions/articles/158000470569-are-there-any-restricted-countries-for-rzr-funded-)
- [RZR Funded terms](https://rzrfunded.com/terms-conditions/)
