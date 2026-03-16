
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from load import clean_rides

# ── CHART 5: Driver Performance Distribution ──────────────────────────────────
BG      = '#1D1D20'
TEXT    = '#fbfbff'
SUBTEXT = '#909094'
RAPIDO  = '#FFB482'
UBER    = '#A1C9F4'
GREEN   = '#8DE5A1'
GOLD    = '#ffd400'

_cr = clean_rides.copy()
_comp = _cr[_cr['ride_status'] == 'completed']
_valid = _comp[_comp['driver_rating'] > 0]

# Per-driver aggregation
_driver_stats = _valid.groupby('driver_id').agg(
    total_rides   = ('ride_id', 'count'),
    avg_rating    = ('driver_rating', 'mean'),
    total_revenue = ('fare_amount', 'sum'),
    avg_fare      = ('fare_amount', 'mean'),
    platform      = ('platform', lambda x: x.mode()[0])
).reset_index()

# ── Figure A: Driver Rating Distribution ─────────────────────────────────────
fig_driver_ratings, ax = plt.subplots(figsize=(12, 6))
fig_driver_ratings.patch.set_facecolor(BG)
ax.set_facecolor(BG)

_bins = np.arange(1.0, 5.15, 0.1)
for _plat, _clr in [('Rapido', RAPIDO), ('Uber', UBER)]:
    _data = _driver_stats.loc[_driver_stats['platform'] == _plat, 'avg_rating']
    ax.hist(_data, bins=_bins, alpha=0.75, color=_clr, label=_plat, edgecolor='none')

ax.axvline(_driver_stats['avg_rating'].mean(), color=GOLD, linewidth=2, linestyle='--',
           label=f'Overall Avg: {_driver_stats["avg_rating"].mean():.2f}')

ax.set_title('Driver Rating Distribution by Platform', fontsize=15, fontweight='bold',
             color=TEXT, pad=14)
ax.set_xlabel('Average Driver Rating', fontsize=11, color=SUBTEXT)
ax.set_ylabel('Number of Drivers', fontsize=11, color=SUBTEXT)
ax.tick_params(colors=SUBTEXT)
ax.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax.grid(axis='y', color='#3a3a3f', linewidth=0.5, alpha=0.5)
ax.legend(frameon=False, labelcolor=TEXT, fontsize=11)
plt.tight_layout()
plt.savefig('driver_ratings.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── Figure B: Rides vs Revenue scatter per driver (top 400 sample) ─────────────
_sample = _driver_stats.sample(min(400, len(_driver_stats)), random_state=42)
fig_driver_scatter, ax2 = plt.subplots(figsize=(12, 6))
fig_driver_scatter.patch.set_facecolor(BG)
ax2.set_facecolor(BG)

for _plat, _clr in [('Rapido', RAPIDO), ('Uber', UBER)]:
    _s = _sample[_sample['platform'] == _plat]
    ax2.scatter(_s['total_rides'], _s['total_revenue'] / 1000,
                alpha=0.65, s=_s['avg_rating'] * 10,
                color=_clr, label=_plat, edgecolors='none')

ax2.set_title('Driver: Total Rides vs Total Revenue (bubble = avg rating)', fontsize=14,
              fontweight='bold', color=TEXT, pad=14)
ax2.set_xlabel('Total Rides Completed', fontsize=11, color=SUBTEXT)
ax2.set_ylabel('Total Revenue (₹ thousands)', fontsize=11, color=SUBTEXT)
ax2.tick_params(colors=SUBTEXT)
ax2.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax2.grid(color='#3a3a3f', linewidth=0.4, alpha=0.4)
ax2.yaxis.set_major_formatter(mticker.StrMethodFormatter('₹{x:.0f}K'))
ax2.legend(frameon=False, labelcolor=TEXT, fontsize=11)
plt.tight_layout()
plt.savefig('driver_scatter.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── Insight ───────────────────────────────────────────────────────────────────
_top10_drivers = _driver_stats.nlargest(10, 'total_revenue')
_low_rating_pct = (_driver_stats['avg_rating'] < 3.5).mean() * 100
print(f"🚘  Driver Performance Insight:")
print(f"    Total unique drivers: {len(_driver_stats):,}")
print(f"    Avg rating across all drivers: {_driver_stats['avg_rating'].mean():.2f} ⭐")
print(f"    Drivers with avg rating < 3.5: {_low_rating_pct:.1f}%")
print(f"    Top driver revenue: ₹{_top10_drivers['total_revenue'].iloc[0]:,.2f}")
print(f"    Charts saved → driver_ratings.png & driver_scatter.png ✅")
