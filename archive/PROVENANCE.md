# Provenance

`tables.json` (sha256 cc23f8dbe354e8e853ad21881b67f80c89933a4db3b50e5eb7f93dc32c1eb848): the "Deposit Products" table from each of the 70 monthly pages the FDIC lists under Previous Rates, 1 April 2021 to 21 December 2026 (https://www.fdic.gov/national-rates-and-rate-caps/national-rates-and-rate-caps-previous-rates): for each product the national deposit rate and the market yield beside it, as printed. Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. The scheduled job reads the newest pages and updates `data/` only.

The pages of 16 May, 21 June and 18 July 2022 say in their text that they are "as of" 26 February 2021. That is a leftover; the dates here come from the FDIC's list.

Licence: the averages are calculated and published by the FDIC, a US federal agency, and US government works are in the public domain in the United States (https://www.usa.gov/government-copyright). The FDIC's site has no licence statement of its own for this table. It says its calculations use bank rates from S&P Capital IQ Pro and SNL Financial Data; none of those bank-by-bank rates are here. The Federal Reserve rate is from the Federal Reserve Bank of New York and the yields are from the US Treasury, both as printed by the FDIC.

Changes made: one row per page, plain column names. Left out: the rate caps, which follow from these columns by a fixed rule, and the 48-month market yield, where the FDIC repeats the 36-month one. No rate altered.
