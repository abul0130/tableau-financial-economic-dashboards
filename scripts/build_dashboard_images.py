"""Build dashboard PNGs and the standalone HTML preview from the repo CSV.

Data: World Bank WDI, Malaysia 2015-2024 (see README for indicator codes).
Run: python3 scripts/build_dashboard_images.py
Outputs: images/dashboard.png, images/chart_gdp_inflation.png,
         images/chart_unemployment.png, images/chart_gdp_bars.png,
         dashboard_preview.html
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "data", "malaysia_economic_indicators_2015_2024.csv")
IMG_DIR = os.path.join(ROOT, "images")

BLUE, RED, GREEN, GREY, DARK = "#2563EB", "#DC2626", "#059669", "#6B7280", "#111827"
BG, CARD = "#F3F6FB", "#FFFFFF"

with open(CSV_PATH, newline="") as f:
    rows = list(csv.DictReader(f))
years = [int(r["year"]) for r in rows]
gdp = [float(r["gdp_growth_pct"]) for r in rows]
infl = [float(r["inflation_pct"]) for r in rows]
unemp = [float(r["unemployment_pct"]) for r in rows]

plt.rcParams.update({"font.family": "DejaVu Sans", "axes.edgecolor": "#D1D5DB",
                     "axes.labelcolor": DARK, "xtick.color": GREY, "ytick.color": GREY})


def style_ax(ax, title):
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", color=DARK, pad=10)
    ax.grid(axis="y", color="#E5E7EB", linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=10)


def line_gdp_inflation(ax):
    ax.plot(years, gdp, color=BLUE, lw=3, marker="o", ms=5, label="GDP growth")
    ax.plot(years, infl, color=RED, lw=3, marker="o", ms=5, label="Inflation")
    ax.axhline(0, color="#9CA3AF", ls="--", lw=1)
    ax.axvspan(2019.6, 2021.4, color="#FEF3C7", alpha=0.7, zorder=0)
    ax.annotate("2020: -5.46%", (2020, -5.46), textcoords="offset points",
                xytext=(-8, -18), fontsize=10, color=BLUE, fontweight="bold")
    ax.annotate("2022: 9.03%", (2022, 9.03), textcoords="offset points",
                xytext=(-30, 8), fontsize=10, color=BLUE, fontweight="bold")
    ax.set_xticks(years)
    ax.set_ylabel("% per year")
    ax.legend(frameon=False, loc="upper left", fontsize=10)
    style_ax(ax, "GDP growth vs inflation")


def chart_unemployment(ax):
    ax.fill_between(years, unemp, color=GREEN, alpha=0.18)
    ax.plot(years, unemp, color=GREEN, lw=3, marker="o", ms=5)
    ax.annotate("Peak 2021: 4.64%", (2021, 4.64), textcoords="offset points",
                xytext=(-40, 10), fontsize=10, color=GREEN, fontweight="bold")
    ax.set_xticks(years)
    ax.set_ylim(2.6, 5.1)
    ax.set_ylabel("% of labour force")
    style_ax(ax, "Unemployment rate")


def chart_gdp_bars(ax):
    colors = [RED if v < 0 else BLUE for v in gdp]
    bars = ax.bar([str(y) for y in years], gdp, color=colors, width=0.62)
    ax.axhline(0, color="#9CA3AF", lw=1)
    for b, v in zip(bars, gdp):
        ax.text(b.get_x() + b.get_width() / 2, v + (0.35 if v >= 0 else -0.9),
                f"{v:.1f}", ha="center", fontsize=9, color=DARK)
    ax.set_ylabel("GDP growth %")
    style_ax(ax, "GDP growth by year")


def kpi_card(ax, label, value, delta, color):
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.02, 0.05), 0.96, 0.9,
                                boxstyle="round,pad=0.02,rounding_size=0.06",
                                facecolor=CARD, edgecolor="#E5E7EB"))
    ax.text(0.09, 0.78, label, fontsize=12, color=GREY, transform=ax.transAxes)
    ax.text(0.09, 0.38, value, fontsize=30, fontweight="bold", color=color,
            transform=ax.transAxes)
    ax.text(0.09, 0.14, delta, fontsize=11, color=GREY, transform=ax.transAxes)


def build_dashboard():
    fig = plt.figure(figsize=(16, 10), dpi=200)
    fig.patch.set_facecolor(BG)
    fig.text(0.045, 0.945, "Malaysia Economic Dashboard, 2015-2024", fontsize=26,
             fontweight="bold", color=DARK)
    fig.text(0.045, 0.915, "Growth, prices and jobs for non-technical managers  |  "
             "Source: World Bank World Development Indicators (CC BY 4.0), accessed 24 Dec 2026",
             fontsize=12, color=GREY)
    gs = fig.add_gridspec(3, 3, left=0.045, right=0.965, top=0.875, bottom=0.07,
                          height_ratios=[0.85, 2.1, 1.9], hspace=0.55, wspace=0.22)
    latest, prev = -1, -2
    kpi_card(fig.add_subplot(gs[0, 0]), f"GDP growth ({years[latest]})",
             f"{gdp[latest]:.2f}%", f"{gdp[latest]-gdp[prev]:+.2f} pp vs {years[prev]}", BLUE)
    kpi_card(fig.add_subplot(gs[0, 1]), f"Inflation ({years[latest]})",
             f"{infl[latest]:.2f}%", f"{infl[latest]-infl[prev]:+.2f} pp vs {years[prev]}", RED)
    kpi_card(fig.add_subplot(gs[0, 2]), f"Unemployment ({years[latest]})",
             f"{unemp[latest]:.2f}%", f"{unemp[latest]-unemp[prev]:+.2f} pp vs {years[prev]}", GREEN)
    ax1 = fig.add_subplot(gs[1, :2]); ax1.set_facecolor(CARD); line_gdp_inflation(ax1)
    ax2 = fig.add_subplot(gs[1, 2]); ax2.set_facecolor(CARD); chart_unemployment(ax2)
    ax3 = fig.add_subplot(gs[2, :2]); ax3.set_facecolor(CARD); chart_gdp_bars(ax3)
    ax4 = fig.add_subplot(gs[2, 2]); ax4.axis("off"); ax4.set_facecolor(CARD)
    ax4.add_patch(FancyBboxPatch((0.0, 0.0), 1.0, 1.0,
                                 boxstyle="round,pad=0.01,rounding_size=0.03",
                                 facecolor=CARD, edgecolor="#E5E7EB"))
    ax4.text(0.06, 0.90, "What managers should notice", fontsize=13,
             fontweight="bold", color=DARK, transform=ax4.transAxes)
    notes = ["- GDP fell -5.46% in 2020, rebounded",
             "  9.03% in 2022, then 5.11% in 2024.",
             "- Inflation peaked at 3.87% (2017)",
             "  and eased to 1.83% in 2024.",
             "- Unemployment peaked at 4.64%",
             "  in 2021 and is still 3.85%, above",
             "  the pre-2020 level (3.33%).",
             "",
             "Yellow band = 2020-2021 shock years."]
    ax4.text(0.06, 0.78, "\n".join(notes), fontsize=11.5, color=DARK,
             va="top", transform=ax4.transAxes, linespacing=1.55)
    fig.savefig(os.path.join(IMG_DIR, "dashboard.png"), facecolor=BG)
    plt.close(fig)


def build_single(name, fn, figsize=(10, 5.2)):
    fig, ax = plt.subplots(figsize=figsize, dpi=200)
    fig.patch.set_facecolor(CARD); ax.set_facecolor(CARD)
    fn(ax)
    fig.tight_layout()
    fig.savefig(os.path.join(IMG_DIR, name), facecolor=CARD)
    plt.close(fig)


# ---------- HTML preview with inline SVG charts (no external CDN) ----------
def svg_line(series, width=760, height=300, ymin=None, ymax=None, ylabel="%"):
    allv = [v for _, vals, _ in series for v in vals]
    ymin = min(allv) - 1 if ymin is None else ymin
    ymax = max(allv) + 1 if ymax is None else ymax
    L, R, T, B = 52, 16, 18, 38
    W, H = width - L - R, height - T - B
    X = lambda i: L + W * i / (len(years) - 1)
    Y = lambda v: T + H * (ymax - v) / (ymax - ymin)
    out = [f'<svg viewBox="0 0 {width} {height}" width="100%" role="img">']
    for gv in range(int(ymin) + 1, int(ymax) + 1, 2):
        out.append(f'<line x1="{L}" y1="{Y(gv):.1f}" x2="{L+W}" y2="{Y(gv):.1f}" stroke="#E5E7EB"/>'
                   f'<text x="{L-8}" y="{Y(gv)+4:.1f}" text-anchor="end" font-size="11" fill="#6B7280">{gv}{ylabel}</text>')
    if ymin < 0 < ymax:
        out.append(f'<line x1="{L}" y1="{Y(0):.1f}" x2="{L+W}" y2="{Y(0):.1f}" stroke="#9CA3AF" stroke-dasharray="4"/>')
    for i, y in enumerate(years):
        out.append(f'<text x="{X(i):.1f}" y="{height-14}" text-anchor="middle" font-size="11" fill="#6B7280">{y}</text>')
    for label, vals, color in series:
        pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, v in enumerate(vals))
        out.append(f'<polyline fill="none" stroke="{color}" stroke-width="3" points="{pts}"/>')
        for i, v in enumerate(vals):
            out.append(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4" fill="{color}"><title>{label} {years[i]}: {v:.2f}%</title></circle>')
    out.append("</svg>")
    return "".join(out)


def svg_bars(width=760, height=300):
    L, R, T, B = 52, 16, 26, 38
    W, H = width - L - R, height - T - B
    ymin, ymax = -7, 11
    Y = lambda v: T + H * (ymax - v) / (ymax - ymin)
    bw = W / len(years) * 0.58
    out = [f'<svg viewBox="0 0 {width} {height}" width="100%" role="img">',
           f'<line x1="{L}" y1="{Y(0):.1f}" x2="{L+W}" y2="{Y(0):.1f}" stroke="#9CA3AF"/>']
    for i, (y, v) in enumerate(zip(years, gdp)):
        x = L + W * (i + 0.5) / len(years) - bw / 2
        top, bot = min(Y(v), Y(0)), max(Y(v), Y(0))
        color = RED if v < 0 else BLUE
        out.append(f'<rect x="{x:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{bot-top:.1f}" fill="{color}" rx="3">'
                   f'<title>GDP growth {y}: {v:.2f}%</title></rect>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{(top-6 if v>=0 else bot+16):.1f}" text-anchor="middle" font-size="11" fill="{DARK}">{v:.1f}</text>')
        out.append(f'<text x="{x+bw/2:.1f}" y="{height-14}" text-anchor="middle" font-size="11" fill="#6B7280">{y}</text>')
    out.append("</svg>")
    return "".join(out)


def build_html():
    rows_html = "".join(
        f"<tr><td>{y}</td><td>{g:.2f}</td><td>{i:.2f}</td><td>{u:.2f}</td></tr>"
        for y, g, i, u in zip(years, gdp, infl, unemp))
    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Malaysia Economic Dashboard 2015-2024</title>
<style>
body{{font-family:Arial,Helvetica,sans-serif;margin:0;background:#F3F6FB;color:#111827}}
.wrap{{max-width:980px;margin:0 auto;padding:28px 20px 40px}}
h1{{margin:0 0 6px;font-size:30px}} .sub{{color:#6B7280;margin:0 0 20px}}
.cards{{display:flex;gap:16px;flex-wrap:wrap;margin-bottom:18px}}
.card{{background:#fff;border:1px solid #E5E7EB;border-radius:14px;padding:18px 22px;flex:1;min-width:200px}}
.card .label{{color:#6B7280}} .big{{font-size:38px;font-weight:bold;margin:6px 0}}
.blue{{color:{BLUE}}} .red{{color:{RED}}} .green{{color:{GREEN}}}
.panel{{background:#fff;border:1px solid #E5E7EB;border-radius:14px;padding:18px 22px;margin-bottom:18px}}
.panel h2{{margin:0 0 4px;font-size:19px}} .note{{color:#6B7280;margin:6px 0 0}}
img.dash{{width:100%;border:1px solid #E5E7EB;border-radius:14px}}
table{{border-collapse:collapse;width:100%}} td,th{{border:1px solid #E5E7EB;padding:7px 12px;text-align:right}}
th{{background:#F3F4F6}} td:first-child,th:first-child{{text-align:left}}
</style></head><body><div class="wrap">
<h1>Malaysia Economic Dashboard, 2015-2024</h1>
<p class="sub">Growth, prices and jobs for non-technical managers. Source: World Bank World Development Indicators (CC BY 4.0), accessed 24 December 2026.</p>
<div class="cards">
<div class="card"><div class="label">GDP growth (2024)</div><div class="big blue">{gdp[-1]:.2f}%</div><div>{gdp[-1]-gdp[-2]:+.2f} pp vs 2023</div></div>
<div class="card"><div class="label">Inflation (2024)</div><div class="big red">{infl[-1]:.2f}%</div><div>{infl[-1]-infl[-2]:+.2f} pp vs 2023</div></div>
<div class="card"><div class="label">Unemployment (2024)</div><div class="big green">{unemp[-1]:.2f}%</div><div>{unemp[-1]-unemp[-2]:+.2f} pp vs 2023</div></div>
</div>
<div class="panel"><h2>Dashboard view</h2>
<img class="dash" src="images/dashboard.png" alt="Malaysia economic dashboard with KPI cards and charts">
<p class="note">Same layout as the Tableau dashboard: KPIs first, trends second, detail below.</p></div>
<div class="panel"><h2>GDP growth vs inflation</h2>
{svg_line([("GDP growth", gdp, BLUE), ("Inflation", infl, RED)])}
<p class="note"><span class="blue"><b>GDP growth</b></span> fell to -5.46% in 2020 and rebounded to 9.03% in 2022. <span class="red"><b>Inflation</b></span> peaked at 3.87% in 2017 and eased to 1.83% in 2024. Dashed line = 0%. Hover a point for its value.</p></div>
<div class="panel"><h2>Unemployment rate</h2>
{svg_line([("Unemployment", unemp, GREEN)], ymin=2.6, ymax=5.1)}
<p class="note">Unemployment peaked at 4.64% in 2021 and was 3.85% in 2024, still above the pre-2020 level of 3.33%.</p></div>
<div class="panel"><h2>GDP growth by year</h2>
{svg_bars()}
<p class="note">Only 2020 is negative (red). The 2022 bar (9.03%) is the post-shock rebound.</p></div>
<div class="panel"><h2>Data table</h2>
<table><tr><th>Year</th><th>GDP growth %</th><th>Inflation %</th><th>Unemployment %</th></tr>{rows_html}</table>
<p class="note">Values as published by the World Bank, rounded to two decimals. No values estimated or imputed.</p></div>
</div></body></html>
"""
    with open(os.path.join(ROOT, "dashboard_preview.html"), "w") as f:
        f.write(html)


if __name__ == "__main__":
    os.makedirs(IMG_DIR, exist_ok=True)
    build_dashboard()
    build_single("chart_gdp_inflation.png", line_gdp_inflation)
    build_single("chart_unemployment.png", chart_unemployment)
    build_single("chart_gdp_bars.png", chart_gdp_bars)
    build_html()
    print("built dashboard images + dashboard_preview.html")
