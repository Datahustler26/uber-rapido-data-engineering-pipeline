
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from load import clean_rides 

# ── CHART 6: Cancellation Rate Analysis by Platform / City / Time ─────────────
BG      = '#1D1D20'
TEXT    = '#fbfbff'
SUBTEXT = '#909094'
RAPIDO  = '#FFB482'
UBER    = '#A1C9F4'
CANCEL  = '#f04438'
NOSHOW  = '#D0BBFF'
COLORS  = ['#A1C9F4','#FFB482','#8DE5A1','#FF9F9B','#D0BBFF','#ffd400','#E377C2','#C49C94']

_cr = clean_rides.copy()

# ── A) Cancellation rate by Platform ─────────────────────────────────────────
_plat_cancel = (
    _cr.groupby('platform')['ride_status']
    .apply(lambda x: (x == 'cancelled').sum() / len(x) * 100)
    .reset_index(name='cancel_rate')
)
_plat_noshow = (
    _cr.groupby('platform')['ride_status']
    .apply(lambda x: (x == 'no-show').sum() / len(x) * 100)
    .reset_index(name='noshow_rate')
)
_plat_rates = _plat_cancel.merge(_plat_noshow, on='platform')

fig_cancel_platform, ax = plt.subplots(figsize=(10, 5))
fig_cancel_platform.patch.set_facecolor(BG)
ax.set_facecolor(BG)
_x = np.arange(len(_plat_rates))
_w = 0.38
ax.bar(_x - _w/2, _plat_rates['cancel_rate'], width=_w, color=CANCEL, alpha=0.9, label='Cancelled')
ax.bar(_x + _w/2, _plat_rates['noshow_rate'], width=_w, color=NOSHOW, alpha=0.9, label='No-Show')
for _i, (_r, _n) in enumerate(zip(_plat_rates['cancel_rate'], _plat_rates['noshow_rate'])):
    ax.text(_i - _w/2, _r + 0.1, f'{_r:.1f}%', ha='center', va='bottom', color=TEXT, fontsize=10)
    ax.text(_i + _w/2, _n + 0.1, f'{_n:.1f}%', ha='center', va='bottom', color=TEXT, fontsize=10)
ax.set_xticks(_x)
ax.set_xticklabels(_plat_rates['platform'], fontsize=12, color=TEXT)
ax.set_title('Cancellation & No-Show Rates by Platform', fontsize=15, fontweight='bold', color=TEXT, pad=14)
ax.set_ylabel('Rate (%)', fontsize=11, color=SUBTEXT)
ax.tick_params(axis='y', colors=SUBTEXT)
ax.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax.grid(axis='y', color='#3a3a3f', linewidth=0.5, alpha=0.5)
ax.legend(frameon=False, labelcolor=TEXT, fontsize=11)
plt.tight_layout()
plt.savefig('cancel_by_platform.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── B) Cancellation rate by City ─────────────────────────────────────────────
_city_cancel = (
    _cr.groupby('city')['ride_status']
    .apply(lambda x: (x == 'cancelled').sum() / len(x) * 100)
    .sort_values(ascending=False)
    .reset_index(name='cancel_rate')
)

fig_cancel_city, ax2 = plt.subplots(figsize=(12, 6))
fig_cancel_city.patch.set_facecolor(BG)
ax2.set_facecolor(BG)
_bars = ax2.bar(_city_cancel['city'], _city_cancel['cancel_rate'],
                color=COLORS[:len(_city_cancel)], width=0.6)
for _b in _bars:
    ax2.text(_b.get_x() + _b.get_width()/2, _b.get_height() + 0.1,
             f'{_b.get_height():.1f}%', ha='center', va='bottom', color=TEXT, fontsize=9.5)
ax2.set_title('Cancellation Rate by City', fontsize=15, fontweight='bold', color=TEXT, pad=14)
ax2.set_xlabel('City', fontsize=11, color=SUBTEXT)
ax2.set_ylabel('Cancellation Rate (%)', fontsize=11, color=SUBTEXT)
ax2.tick_params(axis='x', colors=TEXT, rotation=15)
ax2.tick_params(axis='y', colors=SUBTEXT)
ax2.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax2.grid(axis='y', color='#3a3a3f', linewidth=0.5, alpha=0.5)
plt.tight_layout()
plt.savefig('cancel_by_city.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── C) Cancellation rate by Time of Day ──────────────────────────────────────
_tod_cancel = (
    _cr.groupby('time_of_day', observed=False)['ride_status']
    .apply(lambda x: (x == 'cancelled').sum() / len(x) * 100)
    .reset_index(name='cancel_rate')
)
_tod_order = ['Morning', 'Afternoon', 'Evening', 'Night']
_tod_cancel['time_of_day'] = pd.Categorical(_tod_cancel['time_of_day'].astype(str),
                                             categories=_tod_order, ordered=True)
_tod_cancel = _tod_cancel.sort_values('time_of_day')

fig_cancel_time, ax3 = plt.subplots(figsize=(10, 5))
fig_cancel_time.patch.set_facecolor(BG)
ax3.set_facecolor(BG)
_tod_colors = ['#A1C9F4', '#FFB482', '#ffd400', '#D0BBFF']
_bars3 = ax3.bar(_tod_cancel['time_of_day'].astype(str), _tod_cancel['cancel_rate'],
                 color=_tod_colors, width=0.55)
for _b in _bars3:
    ax3.text(_b.get_x() + _b.get_width()/2, _b.get_height() + 0.1,
             f'{_b.get_height():.1f}%', ha='center', va='bottom', color=TEXT, fontsize=11)
ax3.set_title('Cancellation Rate by Time of Day', fontsize=15, fontweight='bold', color=TEXT, pad=14)
ax3.set_xlabel('Time of Day', fontsize=11, color=SUBTEXT)
ax3.set_ylabel('Cancellation Rate (%)', fontsize=11, color=SUBTEXT)
ax3.tick_params(axis='x', colors=TEXT)
ax3.tick_params(axis='y', colors=SUBTEXT)
ax3.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax3.grid(axis='y', color='#3a3a3f', linewidth=0.5, alpha=0.5)
plt.tight_layout()
plt.savefig('cancel_by_time.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── Insight ───────────────────────────────────────────────────────────────────
_overall_cancel = (_cr['ride_status'] == 'cancelled').mean() * 100
_highest_city = _city_cancel.iloc[0]
_highest_tod  = _tod_cancel.loc[_tod_cancel['cancel_rate'].idxmax()]
print(f"🚫  Cancellation Analysis Insight:")
print(f"    Overall cancellation rate: {_overall_cancel:.1f}%")
print(f"    Highest city: {_highest_city['city']} ({_highest_city['cancel_rate']:.1f}%)")
print(f"    Highest time slot: {_highest_tod['time_of_day']} ({_highest_tod['cancel_rate']:.1f}%)")
for _, _row in _plat_rates.iterrows():
    print(f"    {_row['platform']}: Cancel={_row['cancel_rate']:.1f}%  No-Show={_row['noshow_rate']:.1f}%")
print(f"    Charts saved → cancel_by_platform.png, cancel_by_city.png, cancel_by_time.png ✅")
