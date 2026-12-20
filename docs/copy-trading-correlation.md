# MetaTrader copy trading correlation arithmetic

Copying trades to several accounts increases operational distribution. It does not automatically increase decision diversity. If the accounts copy one master, or if their masters trade correlated markets, one losing session can consume room in every account at once.

This guide documents a transparent way to measure that behavior from daily account results. It is educational arithmetic, not financial advice, a value-at-risk model, or a prediction of future correlation.

## Input shape

Use one row per day. Put each account's daily net profit or loss in the same column order on every row.

```text
120 110 95
-80 -75 -60
40 30 55
```

Rules:

1. Use net daily profit or loss, not balance.
2. Include losing days.
3. Keep rows aligned by day.
4. Use the same account order in every row.
5. Prefer at least 20 complete days. Smaller samples are noisy.
6. Skip incomplete rows instead of guessing missing values.

Two to five accounts are enough for a readable operational review. More accounts can be analyzed with the same formulas, but a pasted matrix becomes harder to inspect.

## Pearson pair correlation

For account series `x` and `y`, calculate each mean, then:

```text
sxx = sum((xi - mean(x))^2)
syy = sum((yi - mean(y))^2)
sxy = sum((xi - mean(x)) * (yi - mean(y)))
r = sxy / (sqrt(sxx) * sqrt(syy))
```

Interpretation:

```text
r near +1  series move together linearly
r near 0   little linear co-movement in the sample
r near -1  series move opposite each other linearly
```

If either series is constant, its variance is zero and Pearson correlation is undefined. Do not silently convert that case to zero. Zero means measured lack of linear co-movement. Undefined means the calculation cannot be made from that series.

Pearson correlation measures linear co-movement only. It does not measure causation, tail dependence, gap risk, liquidity, execution quality, or whether copying is permitted.

## Average pair correlation

For `n` accounts, calculate every unique pair. Average the defined pair values.

```text
average correlation = sum(pair correlations) / number of defined pairs
```

If any pair is undefined, say exactly which pairs were excluded. A dashboard that hides undefined pairs can make the result look more precise than it is.

## Effective independent account heuristic

A simple heuristic is:

```text
effective independent accounts = n / (1 + (n - 1) * average correlation)
```

Example with three accounts and average correlation `0.986`:

```text
3 / (1 + 2 * 0.986) = 1.009 effective independent accounts
```

This does not mean the accounts literally become one account. It means the pasted results behave much more like one shared decision stream than three independent streams. Treat the figure as a communication heuristic, not a risk model.

The formula is undefined or unstable when the denominator approaches zero. A valid correlation matrix normally constrains the average, but rounded or inconsistent data can still produce edge cases. Display an undefined state rather than inventing a number.

## Shared loss-day arithmetic

Correlation coefficients are abstract. Shared loss days are concrete:

```text
shared loss day = a day where every account has net profit or loss below zero
shared loss day percent = shared loss days / complete days * 100
worst shared loss day = minimum sum of account results across shared loss days
worst combined day = minimum sum of account results across all complete days
```

These measures answer operational questions directly:

- Did every account lose on the same days?
- How large was the worst synchronized loss?
- Did account count reduce the bad day, or replicate it?

## Worked example

Using twenty rows and three accounts with these pair correlations:

```text
A1 vs A2 = 0.99777897
A1 vs A3 = 0.98534702
A2 vs A3 = 0.97544346
```

The arithmetic is:

```text
average correlation = 0.98618982
effective independent accounts = 1.00929234
shared loss days = 9 of 20
shared loss day percent = 45%
worst shared loss day = -430
worst combined day = -430
combined total = 350
```

The correct interpretation is narrow: in this sample, the accounts moved together almost all the time. Nine days were negative across all three accounts. Adding accounts did not create meaningful decision diversity in the pasted results.

It does not prove the future correlation will remain high. It also does not mean every account had the same execution result. Broker symbols, contract sizes, spread, latency, partial fills, and rejected orders can still make account outcomes differ.

## Copy trading interpretation

Copy trading adds two separate questions:

1. Are the underlying decisions or markets correlated?
2. Did each account execute the copied instruction in the same way?

Correlation analysis addresses only the first question. Execution evidence is still needed for the second. A complete review should include target symbol, requested volume, executed volume, status, latency, slippage, skip reason, rejection reason, and account-specific rule state.

A copier can enforce sizing limits, pause rules, access boundaries, and honest records. It cannot make correlated strategies independent and cannot truthfully promise that losses will be diversified away.

## Operational checklist

Before adding another follower account or master strategy, record:

- daily profit or loss rows with dates and timezone,
- complete sample length,
- excluded or incomplete rows,
- pair correlation matrix,
- average pair correlation,
- highest positive pair,
- effective independent account heuristic,
- shared loss days,
- worst shared loss day,
- worst combined day,
- broker and account currency for each account,
- position accounting mode where relevant,
- copy execution statuses and skip reasons,
- whether any prop firm or investor rule limits the combined exposure.

## Free calculator

Tickwire Mentor's [copy trading correlation calculator](https://mentor.tickwire.io/copy-trading-correlation-calculator) implements this paste-based model in the browser. It stores nothing, connects to no broker, shows undefined constant-series pairs honestly, and exposes the pair matrix, shared loss days, combined worst day, and effective independent account heuristic.
