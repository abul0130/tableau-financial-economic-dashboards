
# Tableau Financial and Economic Dashboards

Interactive financial and economic dashboards for non-technical audiences and managers, built by **Abul Hosen** (Bachelor of Finance (Islamic Finance), Albukhary International University, Kedah, Malaysia).

## Dashboard preview

![Malaysia Economic Dashboard, 2015-2024: KPI cards for GDP growth, inflation and unemployment, with line, area and bar charts](images/dashboard.png)

The dashboard above is the visual output of this project: headline KPI cards for 2024 (GDP growth **5.11%**, inflation **1.83%**, unemployment **3.85%**), a GDP growth vs inflation line chart showing the 2020 contraction (-5.46%) and 2022 rebound (9.03%), an unemployment chart peaking at 4.64% in 2021, and GDP growth by year as bars. Open `dashboard_preview.html` in a browser for the same dashboard with hover values on every chart point, no Tableau installation needed.

### Individual charts

![GDP growth vs inflation line chart, Malaysia 2015-2024](images/chart_gdp_inflation.png)

![Unemployment rate chart, Malaysia 2015-2024](images/chart_unemployment.png)

![GDP growth by year bar chart, Malaysia 2015-2024](images/chart_gdp_bars.png)

## What this project shows
- How to turn published economic indicators into a manager-friendly Tableau dashboard: headline KPIs first, trend second, detail on demand.
- A dashboard-ready dataset for Malaysia, 2015-2024, with three indicators that managers actually ask about: GDP growth, inflation and unemployment.
- The exact Tableau build specification: worksheets, calculated fields, parameters, filters, actions and formatting, so the workbook can be rebuilt in Tableau Desktop / Tableau Public in under an hour.
- A standalone HTML preview (`dashboard_preview.html`) that mirrors the Tableau layout, for readers who do not have Tableau installed.

## Headline findings (from the data in this repo)
- GDP growth fell to **-5.46% in 2020** and rebounded to **9.03% in 2022**, then moderated to 3.54% in 2023 and 5.11% in 2024.
- Inflation was negative in 2020 (-1.14%), peaked at **3.87% in 2017** in this window, and eased to 1.83% in 2024.
- Unemployment rose from 3.33% in 2019 to **4.64% in 2021**, and was still 3.85% in 2024, above the pre-2020 level.
- The 2020 shock is visible in all three KPIs at once, which is why the dashboard uses one shared year filter and one annotation band for 2020-2021.

## Repository contents
| Path | Contents |
|---|---|
| `data/malaysia_economic_indicators_2015_2024.csv` | Wide-format dashboard source, one row per year |
| `data/malaysia_indicators_long_2015_2024.csv` | Long/tidy format for Tableau indicator switching |
| `tableau/workbook_specification.md` | Full build spec: sheets, fields, calculations, filters, actions |
| `tableau/calculated_fields.md` | Copy-paste Tableau calculated field formulas |
| `tableau/Malaysia_Economic_Dashboard.twb` | Tableau workbook XML skeleton pointing at the CSV extract |
| `images/dashboard.png` | Full dashboard image: KPI cards, line, area and bar charts |
| `images/chart_gdp_inflation.png` | GDP growth vs inflation chart |
| `images/chart_unemployment.png` | Unemployment rate chart |
| `images/chart_gdp_bars.png` | GDP growth by year bar chart |
| `dashboard_preview.html` | Standalone dashboard preview with charts and hover values (no Tableau needed) |
| `scripts/build_dashboard_images.py` | Regenerates dashboard/chart PNGs and the HTML preview from the CSV |
| `docs/dashboard_design_guide.md` | Design choices for non-technical managers |
| `docs/data_dictionary.md` | Indicator definitions, codes, units, source |
| `scripts/build_excel_workbook.py` | Regenerates the Excel version of the dataset with KPI sheet |

## How to use in Tableau
1. Open Tableau Desktop or Tableau Public.
2. Connect to `data/malaysia_indicators_long_2015_2024.csv` (Text File connection).
3. Follow `tableau/workbook_specification.md` sheet by sheet; paste formulas from `tableau/calculated_fields.md`.
4. Publish to Tableau Public, or export the dashboard as PDF/PNG for management packs.

## Data sources
World Bank, World Development Indicators (CC BY 4.0), accessed 24 December 2026:
- GDP growth (annual %): `NY.GDP.MKTP.KD.ZG`
- Inflation, consumer prices (annual %): `FP.CPI.TOTL.ZG`
- Unemployment, total (% of total labor force) (modeled ILO estimate): `SL.UEM.TOTL.ZS`

Values are reproduced as published, rounded to two decimals. No values were estimated, interpolated or imputed.

## Limitations
- Annual data only; the dashboard shows direction and turning points, not monthly timing.
- Unemployment is a modeled ILO estimate, not a survey count; compare with DOSM releases before operational decisions.
- Three indicators by design. The long-format file makes adding indicators (exchange rate, current account) a data task, not a redesign.

## Author
Abul Hosen — finance student and research intern. GitHub: https://github.com/abul0130
