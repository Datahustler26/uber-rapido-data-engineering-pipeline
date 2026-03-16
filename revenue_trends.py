import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# import dataset from load.py
from load import clean_rides

# ── CHART: Revenue Trends Over Time by Platform ─────────────────────────

# Colors
BG = '#1D1D20'
TEXT = '#fbfbff'
SUBTEXT = '#909094'
RAPIDO = '#FFB482'
UBER = '#A1C9F4'
TOTAL = '#8DE5A1'

# Copy dataset
_cr = clean_rides.copy()

# Convert datetime
_cr['ride_start_time'] = pd.to_datetime(_cr['ride_start_time'])

# Create month column
_cr['month_year'] = _cr['ride_start_time'].dt.to_period('M')

# Filter completed rides
_completed = _cr[_cr['ride_status'] == 'completed'].copy()

# Monthly revenue by platform
monthly = (
    _completed.groupby(['month_year', 'platform'])['fare_amount']
    .sum()
    .unstack(fill_value=0)
)

months = [str(m) for m in monthly.index]
x = range(len(months))

# ── Plot ─────────────────────────────────────────────────────

fig, ax = plt.subplots(figsize=(14,6))

fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

colors = {
    'Rapido': RAPIDO,
    'Uber': UBER
}

for platform in monthly.columns:

    values = monthly[platform].values / 1000

    ax.plot(
        x,
        values,
        linewidth=2.5,
        marker='o',
        markersize=5,
        label=platform,
        color=colors.get(platform, TOTAL)
    )

    ax.fill_between(
        x,
        values,
        alpha=0.12,
        color=colors.get(platform, TOTAL)
    )

# Total revenue line
total_monthly = monthly.sum(axis=1).values / 1000

ax.plot(
    x,
    total_monthly,
    linewidth=2,
    linestyle='--',
    marker='s',
    markersize=4,
    label='Total',
    color=TOTAL,
    alpha=0.85
)

# Styling
ax.set_title(
    "Monthly Revenue Trends by Platform",
    fontsize=16,
    fontweight='bold',
    color=TEXT,
    pad=16
)

ax.set_xlabel("Month", fontsize=11, color=SUBTEXT)
ax.set_ylabel("Revenue (₹ thousands)", fontsize=11, color=SUBTEXT)

ax.set_xticks(list(x))
ax.set_xticklabels(months, rotation=45, ha='right', fontsize=8, color=SUBTEXT)

ax.yaxis.set_major_formatter(mticker.StrMethodFormatter('₹{x:.0f}K'))

ax.tick_params(colors=SUBTEXT)

ax.grid(axis='y', color='#3a3a3f', linewidth=0.6, alpha=0.6)

ax.legend(frameon=False)

plt.tight_layout()

plt.savefig(
    "revenue_trends.png",
    dpi=120,
    bbox_inches="tight",
    facecolor=BG
)

plt.close()

# ── Insights ─────────────────────────────────────────────────

peak_month = monthly.sum(axis=1).idxmax()

peak_rev = monthly.sum(axis=1).max() / 1000

uber_share = monthly['Uber'].sum() / monthly.sum().sum() * 100

print("Revenue Trends Insight:")
print("Peak month:", peak_month, "Revenue:", round(peak_rev,1),"K")

print("Uber Revenue Share:", round(uber_share,1),"%")
print("Rapido Revenue Share:", round(100-uber_share,1),"%")

print("Chart saved as: revenue_trends.png")