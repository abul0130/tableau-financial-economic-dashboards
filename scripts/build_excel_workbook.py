
"""Regenerate the Excel version of the dashboard dataset.
Usage: python scripts/build_excel_workbook.py
Requires: openpyxl. Output: data/malaysia_economic_indicators_2015_2024.xlsx
"""
import csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

rows = list(csv.DictReader(open("data/malaysia_economic_indicators_2015_2024.csv")))
wb = Workbook()
ws = wb.active
ws.title = "Indicators"
headers = list(rows[0].keys())
ws.append(headers)
for c in ws[1]:
    c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="2563EB")
for r in rows:
    ws.append([int(r["year"]), r["country"], r["country_code"],
               float(r["gdp_growth_pct"]), float(r["inflation_pct"]),
               float(r["unemployment_pct"])])
for col in "ABCDEF":
    ws.column_dimensions[col].width = 18
kpi = wb.create_sheet("KPI_Latest_Year")
latest, prev = rows[-1], rows[-2]
kpi.append(["Indicator", "Latest year", "Value %", "Change vs previous year (pp)"])
for key, label in [("gdp_growth_pct", "GDP growth"),
                   ("inflation_pct", "Inflation"),
                   ("unemployment_pct", "Unemployment")]:
    kpi.append([label, int(latest["year"]), float(latest[key]),
                round(float(latest[key]) - float(prev[key]), 2)])
wb.save("data/malaysia_economic_indicators_2015_2024.xlsx")
print("Workbook written.")
