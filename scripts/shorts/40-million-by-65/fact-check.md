# Fact-check: $1 Million by 65

Math: future value of monthly deposits, end of each month, 7% a year compounded monthly (0.5833% a month), target $1,000,000 at 65.
Formula: payment = 1,000,000 x i / ((1 + i)^n - 1), i = 0.07/12, n = months until 65. Computed in Python.

| Start age | Months | Monthly needed | Total put in | Growth |
|---|---|---|---|---|
| 22 (Jay) | 516 | $305 | $157,503 | $842,497 |
| 30 (Maya) | 420 | $555 | $233,197 | $766,803 |
| 40 (Sam) | 300 | $1,234 | $370,338 | $629,662 |

Script claims:
- "Jay needs $305 a month. Sam needs $1,234." OK.
- "four times more": 1,234 / 305 = 4.05. OK.
- "Jay only puts in about $158,000 ... the other $840,000 is growth": $157,503 and $842,497. OK ("about", "over" rounding).
- "Sam puts in about $370,000, more than twice as much": $370,338 vs $157,503 = 2.35x. OK.
- "18 extra years": 40 - 22 = 18. OK.
- "Maya ... $555 a month": OK.

Why 7%: the S&P 500's long-run average is about 10% a year before inflation and roughly 7% after inflation; 7% is the conservative, commonly used planning number. At 10% the numbers would be $117 / $263 / $754 (still about 6x apart). The script says "At 7% a year" so the assumption is spoken, and the on-screen note says it's not a guarantee.
Not included: taxes, fees, inflation-adjusted value of $1M in 2060s dollars, market ups and downs (real returns vary year to year).

Rules check: hook in ~2 s ("Same goal: $1 million by 65."); juiciest fact ($305 vs $1,234) at ~2-6 s; held-back "so why?" question at ~6-9 s answered at the end; no sentence starts with a number or year; no "save this"; $ before money, % after; hedged lesson ("might not be"); easy question at the end.
