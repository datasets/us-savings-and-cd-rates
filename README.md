The average US savings account paid 0.43% a year at the end of November 2026, while the overnight rate the Federal Reserve steers was 3.89%. That is $4.30 of interest a year on $1,000. This dataset has the average rates on US savings accounts, money market accounts and certificates of deposit (CDs), every month since April 2021, next to Treasury yields.

## What stands out

- **Savings accounts barely moved when interest rates rose.** The Federal Reserve's rate went from under 0.1% in 2021 to 5.33% in 2023 and 2024. The average savings account went from 0.06% to 0.47% at its highest, in early 2024.
- **A one-year CD paid 1.84% at the end of November 2026.** A one-year Treasury yielded 4.64%. On $10,000 that is $184 against $464.
- **Longer CDs paid more than at any time since 2021.** The five-year rate was 1.49%, still less than the one-year rate.
- **Checking accounts that pay interest paid 0.07%.**

## Data

- `data/monthly.csv`: one row for each time the FDIC published: eleven deposit rates, the Federal Reserve's rate and seven Treasury yields. April 2021 has two rows.

## Caveats

- **This is an average, not the best you can get.** Each bank and credit union with data counts by its share of US deposits, so the biggest banks weigh most. Some banks, many of them online, pay far more.
- **Savings rates are for balances of $2,500.** CD and money market rates average the $10,000 and $100,000 levels.
- **The rates are as of the last business day of the month before** the date shown. The table of 21 December 2026 has rates from 30 November. The Federal Reserve raised its rate after that.
- **The Federal Reserve's rate is a yardstick, not an offer.** Banks lend to each other at it. Savers can buy Treasuries, but cannot get this rate directly.
- **It starts in April 2021 on purpose.** The FDIC has figures back to 2009, but worked them out another way: by number of branches and without credit unions. They do not compare.

## Source and licence

Federal Deposit Insurance Corporation (FDIC), [National Rates and Rate Caps](https://www.fdic.gov/national-rates-and-rate-caps), pages of 1 April 2021 to 21 December 2026, retrieved 26 December 2026. The averages are the FDIC's own, worked out from bank rates collected by S&P; no rates of single banks are included. A US government work, [in the public domain](https://www.usa.gov/government-copyright) in the US. We put the monthly pages in one table and gave the columns plain names.

See also [US credit card interest rates](https://datahub.io/core/us-credit-card-interest-rates) and [the Federal Reserve's rate](https://datahub.io/core/us-fed-funds-rate).

## Upkeep

Updated monthly: the FDIC publishes on the third Monday, and a job fetches and checks the rates. Figures quoted here and in the chart text are from the table of 21 December 2026.
