
# Tableau Workbook Specification

Workbook: **Malaysia Economic Dashboard 2015-2024**
Audience: non-technical managers. Reading order: KPI cards, trend, comparison, table.

## Data connection
- Source: `data/malaysia_indicators_long_2015_2024.csv`
- `year` = Dimension (whole number, convert to continuous for trend axis)
- `indicator` = Dimension; `value_pct` = Measure, default aggregation Average (one row per year-indicator, so Average = value)
- Extract filter: none. Data refresh: replace CSV, refresh extract.

## Worksheets
1. **KPI_GDP** — Big number: latest year GDP growth. Filter `indicator = GDP growth`, `year = MAX(year)` via calculated field `Is Latest Year`. Add delta vs previous year as small text.
2. **KPI_Inflation** — Same pattern for inflation.
3. **KPI_Unemployment** — Same pattern for unemployment.
4. **Trend_All_Indicators** — Line chart, `year` continuous on Columns, `value_pct` on Rows, Colour = `indicator`. Reference line at 0. Annotate 2020.
5. **Bars_By_Year** — Bar chart for the indicator chosen in parameter `Selected Indicator`; colour bars by sign (positive/negative).
6. **Data_Table** — Crosstab year x indicator, values to two decimals with % suffix, banded rows.

## Dashboard layout (1200 x 800, fixed)
- Top row: three KPI cards (GDP, Inflation, Unemployment), each with title, big number, year, change vs previous year.
- Middle: Trend_All_Indicators, full width.
- Bottom left: Bars_By_Year. Bottom right: Data_Table.
- Right rail: Year range filter (slider), Indicator parameter control, source note text box.

## Filters and actions
- Year range filter applies to Trend, Bars and Table (not KPI cards, which always show latest year).
- Dashboard action: clicking a year on the trend filters Bars and Table to that year; clearing restores all years.
- Tooltip on every mark: Indicator, Year, Value, Change vs previous year.

## Formatting
- Font: Tableau Book / Arial fallback. KPI numbers 28pt bold, titles 11pt, axis 10pt.
- Colours: GDP #2563EB, Inflation #DC2626, Unemployment #059669. Negative bars #B91C1C, positive #2563EB.
- Number format: `0.00"%"` for values, `+0.00;-0.00` percentage points for changes.
- Every sheet title states the question it answers, e.g. "How fast is the economy growing?"
