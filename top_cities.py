
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from load import clean_rides

# ── CHART 3: Top Cities by Rides and Revenue ──────────────────────────────────
BG      = '#1D1D20'
TEXT    = '#fbfbff'
SUBTEXT = '#909094'
COLORS  = ['#A1C9F4','#FFB482','#8DE5A1','#FF9F9B','#D0BBFF','#ffd400','#E377C2','#C49C94']

_cr = clean_rides.copy()
_comp = _cr[_cr['ride_status'] == 'completed']

_city_rides  = _cr.groupby('city').size().sort_values(ascending=False)
_city_rev    = _comp.groupby('city')['fare_amount'].sum().reindex(_city_rides.index)
_city_avg    = _comp.groupby('city')['fare_amount'].mean().reindex(_city_rides.index)

# ── Figure A: Rides ───────────────────────────────────────────────────────────
fig_top_cities_rides, ax1 = plt.subplots(figsize=(12, 6))
fig_top_cities_rides.patch.set_facecolor(BG)
ax1.set_facecolor(BG)

_bars = ax1.barh(_city_rides.index[::-1], _city_rides.values[::-1], color=COLORS[:len(_city_rides)], height=0.65)
for _b in _bars:
    _w = _b.get_width()
    ax1.text(_w + 10, _b.get_y() + _b.get_height()/2,
             f'{int(_w):,}', va='center', ha='left', color=TEXT, fontsize=9.5)

ax1.set_title('Total Ride Volume by City', fontsize=15, fontweight='bold', color=TEXT, pad=14)
ax1.set_xlabel('Number of Rides', fontsize=11, color=SUBTEXT)
ax1.tick_params(colors=SUBTEXT)
ax1.set_yticklabels(_city_rides.index[::-1], color=TEXT, fontsize=11)
ax1.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax1.grid(axis='x', color='#3a3a3f', linewidth=0.5, alpha=0.5)
ax1.xaxis.set_major_formatter(mticker.StrMethodFormatter('{x:,.0f}'))
ax1.tick_params(axis='x', colors=SUBTEXT)
plt.tight_layout()
plt.savefig('top_cities_rides.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── Figure B: Revenue ─────────────────────────────────────────────────────────
_rev_sorted = _city_rev.sort_values(ascending=False)
fig_top_cities_revenue, ax2 = plt.subplots(figsize=(12, 6))
fig_top_cities_revenue.patch.set_facecolor(BG)
ax2.set_facecolor(BG)

_bars2 = ax2.barh(_rev_sorted.index[::-1], _rev_sorted.values[::-1] / 1000,
                  color=COLORS[:len(_rev_sorted)], height=0.65)
for _b in _bars2:
    _w = _b.get_width()
    ax2.text(_w + 0.5, _b.get_y() + _b.get_height()/2,
             f'₹{_w:.1f}K', va='center', ha='left', color=TEXT, fontsize=9.5)

ax2.set_title('Total Revenue by City (Completed Rides)', fontsize=15, fontweight='bold',
              color=TEXT, pad=14)
ax2.set_xlabel('Revenue (₹ thousands)', fontsize=11, color=SUBTEXT)
ax2.tick_params(colors=SUBTEXT)
ax2.set_yticklabels(_rev_sorted.index[::-1], color=TEXT, fontsize=11)
ax2.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax2.grid(axis='x', color='#3a3a3f', linewidth=0.5, alpha=0.5)
ax2.xaxis.set_major_formatter(mticker.StrMethodFormatter('₹{x:.0f}K'))
ax2.tick_params(axis='x', colors=SUBTEXT)
plt.tight_layout()
plt.savefig('top_cities_revenue.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── Insight ───────────────────────────────────────────────────────────────────
_top3_rides = _city_rides.head(3)
_top3_rev   = _rev_sorted.head(3)
print(f"🏙️  Top Cities Insight:")
print(f"    Top 3 by rides:   {list(_top3_rides.index)}  {list(_top3_rides.values)}")
print(f"    Top 3 by revenue: {list(_top3_rev.index)}  {[f'₹{v/1000:.1f}K' for v in _top3_rev.values]}")
print(f"    Charts saved → top_cities_rides.png & top_cities_revenue.png ✅")
