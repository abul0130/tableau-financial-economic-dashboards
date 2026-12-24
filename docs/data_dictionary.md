
# Data Dictionary

| Column | Type | Definition |
|---|---|---|
| year | integer | Calendar year, 2015-2024 |
| country | text | Malaysia |
| country_code | text | ISO3 code MYS (wide file only) |
| indicator | text | Indicator name as published by the World Bank (long file) |
| indicator_code | text | World Bank WDI series code |
| value_pct / *_pct | number | Value in percent, two decimals |
| unit | text | percent |

## Indicators
- **NY.GDP.MKTP.KD.ZG** — GDP growth (annual %): annual percentage growth of GDP at market prices, constant local currency.
- **FP.CPI.TOTL.ZG** — Inflation, consumer prices (annual %): annual percentage change in consumer prices.
- **SL.UEM.TOTL.ZS** — Unemployment, total (% of total labor force) (modeled ILO estimate).

Source: World Bank, World Development Indicators, CC BY 4.0, accessed 24 December 2026. Missing values, if any in future updates, stay blank; they are never replaced with zero or interpolated.
