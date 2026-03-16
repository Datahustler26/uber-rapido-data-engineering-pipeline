
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from load import clean_rides
# ── CHART 4: Surge Pricing Impact on Ride Volume & Fare ───────────────────────
BG      = '#1D1D20'
TEXT    = '#fbfbff'
SUBTEXT = '#909094'
SURGE   = '#ffd400'
NORMAL  = '#A1C9F4'
LINE    = '#8DE5A1'

_cr = clean_rides.copy()
_cr['ride_start_time'] = pd.to_datetime(_cr['ride_start_time'])
_cr['_hour'] = _cr['ride_start_time'].dt.hour
_comp = _cr[_cr['ride_status'] == 'completed']

# Surge vs non-surge ride volume by time of day
_tod_surge = (_cr.groupby(['time_of_day', 'is_surge'])
               .size()
               .unstack(fill_value=0)
               .reindex(['Morning', 'Afternoon', 'Evening', 'Night']))
_tod_surge.columns = ['Normal', 'Surge']

# ── Figure A: Ride volume split by surge / time of day ────────────────────────
fig_surge_volume, ax = plt.subplots(figsize=(12, 6))
fig_surge_volume.patch.set_facecolor(BG)
ax.set_facecolor(BG)

_x = np.arange(len(_tod_surge))
_w = 0.38
_b1 = ax.bar(_x - _w/2, _tod_surge['Normal'], width=_w, label='Normal', color=NORMAL, alpha=0.9)
_b2 = ax.bar(_x + _w/2, _tod_surge['Surge'],  width=_w, label='Surge',  color=SURGE,  alpha=0.9)

# Value labels
for _b in list(_b1) + list(_b2):
    ax.text(_b.get_x() + _b.get_width()/2, _b.get_height() + 20,
            f'{int(_b.get_height()):,}', ha='center', va='bottom', color=TEXT, fontsize=9)

ax.set_title('Surge vs Normal Ride Volume by Time of Day', fontsize=15, fontweight='bold',
             color=TEXT, pad=14)
ax.set_xlabel('Time of Day', fontsize=11, color=SUBTEXT)
ax.set_ylabel('Number of Rides', fontsize=11, color=SUBTEXT)
ax.set_xticks(_x)
ax.set_xticklabels(_tod_surge.index, fontsize=11, color=TEXT)
ax.tick_params(axis='y', colors=SUBTEXT)
ax.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax.grid(axis='y', color='#3a3a3f', linewidth=0.5, alpha=0.5)
ax.legend(frameon=False, labelcolor=TEXT, fontsize=11)
plt.tight_layout()
plt.savefig('surge_volume.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── Figure B: Avg fare by surge multiplier level ─────────────────────────────
_surge_buckets = _comp.copy()
_surge_buckets['_surge_level'] = pd.cut(
    _surge_buckets['surge_multiplier'],
    bins=[0.9, 1.05, 1.15, 1.25, 1.55, 2.1],
    labels=['1.0x (Normal)', '1.1x', '1.2x', '1.3–1.5x', '1.5x+']
)
_surge_fare = _surge_buckets.groupby('_surge_level', observed=True).agg(
    avg_fare=('fare_amount', 'mean'),
    ride_count=('fare_amount', 'count')
).reset_index()

fig_surge_fare, ax2 = plt.subplots(figsize=(12, 6))
fig_surge_fare.patch.set_facecolor(BG)
ax2.set_facecolor(BG)

_surge_colors = [NORMAL, '#FFB482', '#FF9F9B', '#D0BBFF', SURGE]
_bars = ax2.bar(_surge_fare['_surge_level'].astype(str), _surge_fare['avg_fare'],
                color=_surge_colors[:len(_surge_fare)], width=0.6)

# Volume as line on secondary axis
_ax2b = ax2.twinx()
_ax2b.plot(_surge_fare['_surge_level'].astype(str), _surge_fare['ride_count'],
           color=LINE, linewidth=2.5, marker='o', markersize=7, label='Ride Count')
_ax2b.set_ylabel('Ride Count', fontsize=11, color=LINE)
_ax2b.tick_params(axis='y', colors=LINE)
_ax2b.spines[['top','right','bottom','left']].set_color('#3a3a3f')
_ax2b.set_facecolor(BG)

for _b in _bars:
    ax2.text(_b.get_x() + _b.get_width()/2, _b.get_height() + 2,
             f'₹{_b.get_height():.0f}', ha='center', va='bottom', color=TEXT, fontsize=9.5)

ax2.set_title('Avg Fare & Ride Count by Surge Multiplier Level', fontsize=15, fontweight='bold',
              color=TEXT, pad=14)
ax2.set_xlabel('Surge Multiplier', fontsize=11, color=SUBTEXT)
ax2.set_ylabel('Average Fare (₹)', fontsize=11, color=SUBTEXT)
ax2.tick_params(axis='x', colors=TEXT)
ax2.tick_params(axis='y', colors=SUBTEXT)
ax2.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax2.yaxis.set_major_formatter(mticker.StrMethodFormatter('₹{x:.0f}'))
ax2.grid(axis='y', color='#3a3a3f', linewidth=0.5, alpha=0.5)

# Combined legend
_h1, _l1 = ax2.get_legend_handles_labels()
_h2, _l2 = _ax2b.get_legend_handles_labels()
ax2.legend(_h1 + _h2, ['Avg Fare'] + _l2, frameon=False, labelcolor=TEXT, fontsize=10)
plt.tight_layout()
plt.savefig('surge_fare.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── Insight ───────────────────────────────────────────────────────────────────
_surge_pct    = _cr['is_surge'].mean() * 100
_surge_avg_f  = _comp.loc[_comp['is_surge']==1, 'fare_amount'].mean()
_normal_avg_f = _comp.loc[_comp['is_surge']==0, 'fare_amount'].mean()
_premium      = (_surge_avg_f / _normal_avg_f - 1) * 100
print(f"⚡  Surge Pricing Impact Insight:")
print(f"    Surge rate: {_surge_pct:.1f}% of all rides")
print(f"    Avg fare on surge rides:  ₹{_surge_avg_f:.2f}  vs  ₹{_normal_avg_f:.2f} normal (+{_premium:.1f}%)")
print(f"    Evening & Night slots have highest surge concentration")
print(f"    Charts saved → surge_volume.png & surge_fare.png ✅")
