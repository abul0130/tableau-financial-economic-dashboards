
# Dashboard Design Guide for Non-Technical Managers

## Principles used
1. **Answer first.** KPI cards show the latest value before any chart. A manager should get the story in five seconds.
2. **One filter, everywhere.** The year slider drives every view, so numbers never contradict each other.
3. **Plain-language titles.** "How fast is the economy growing?" beats "NY.GDP.MKTP.KD.ZG by year".
4. **Percentage points, not percent of percent.** Changes in rates are labelled pp to avoid the classic misreading.
5. **Annotate shocks, do not hide them.** The 2020 contraction is labelled, not smoothed away.
6. **Colour means the same thing everywhere.** GDP blue, inflation red, unemployment green on every sheet.
7. **Table for audit.** The crosstab lets finance staff verify every plotted value against the source.

## Accessibility
- Colour pairs checked for contrast on white; values also labelled directly, never colour-only.
- Minimum font 10pt; KPI numbers 28pt.
- Dashboard exports cleanly to PDF for board packs.

## Extending the dashboard
Add rows to the long-format CSV with a new indicator name and code; the parameter list and trend legend pick it up without redesign. Keep one row per year-indicator and leave missing values blank, never zero-filled.
