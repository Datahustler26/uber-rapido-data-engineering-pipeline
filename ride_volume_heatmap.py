
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from load import clean_rides

# ── CHART 2: Ride Volume Heatmap — Hour of Day vs Day of Week ─────────────────
BG      = '#1D1D20'
TEXT    = '#fbfbff'
SUBTEXT = '#909094'

_cr = clean_rides.copy()
_cr['ride_start_time'] = pd.to_datetime(_cr['ride_start_time'])
_cr['_hour'] = _cr['ride_start_time'].dt.hour
_cr['_dow']  = pd.Categorical(
    _cr['day_of_week'],
    categories=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],
    ordered=True
)

# Pivot: rows = days, cols = hours
_pivot = _cr.pivot_table(index='_dow', columns='_hour', values='ride_id',
                         aggfunc='count', fill_value=0)
_pivot.index = [str(i) for i in _pivot.index]

# ── Custom colormap: dark bg → Zerve blue ─────────────────────────────────────
_cmap = mcolors.LinearSegmentedColormap.from_list(
    'zerve_heat', ['#1D1D20', '#1a3a5c', '#1F77B4', '#A1C9F4', '#ffd400'], N=256
)

fig_heatmap, ax = plt.subplots(figsize=(16, 6))
fig_heatmap.patch.set_facecolor(BG)
ax.set_facecolor(BG)

_im = ax.imshow(_pivot.values, aspect='auto', cmap=_cmap, interpolation='nearest')

# Colorbar
_cb = fig_heatmap.colorbar(_im, ax=ax, fraction=0.025, pad=0.02)
_cb.ax.yaxis.set_tick_params(color=SUBTEXT)
_cb.outline.set_edgecolor('#3a3a3f')
for _lbl in _cb.ax.get_yticklabels():
    _lbl.set_color(SUBTEXT)
    _lbl.set_fontsize(8)
_cb.set_label('Ride Count', color=SUBTEXT, fontsize=10)

ax.set_xticks(range(24))
ax.set_xticklabels([f"{h:02d}:00" for h in range(24)], rotation=45, ha='right',
                   fontsize=7.5, color=SUBTEXT)
ax.set_yticks(range(len(_pivot.index)))
ax.set_yticklabels(_pivot.index, fontsize=10, color=TEXT)
ax.set_title('Ride Volume Heatmap — Hour of Day vs Day of Week',
             fontsize=15, fontweight='bold', color=TEXT, pad=14)
ax.set_xlabel('Hour of Day', fontsize=11, color=SUBTEXT)
ax.set_ylabel('Day of Week', fontsize=11, color=SUBTEXT)
ax.spines[['top','right','bottom','left']].set_color('#3a3a3f')
ax.tick_params(which='both', color='#3a3a3f')

plt.tight_layout()
plt.savefig('ride_volume_heatmap.png', dpi=120, bbox_inches='tight', facecolor=BG)
plt.close()

# ── Insight ───────────────────────────────────────────────────────────────────
_peak_idx = np.unravel_index(_pivot.values.argmax(), _pivot.shape)
_peak_day  = _pivot.index[_peak_idx[0]]
_peak_hour = _pivot.columns[_peak_idx[1]]
_peak_cnt  = _pivot.values.max()
_hourly_total = _pivot.sum(axis=0)
_busiest_hours = _hourly_total.nlargest(3).index.tolist()
print(f"🔥  Ride Volume Heatmap Insight:")
print(f"    Peak slot: {_peak_day} at {_peak_hour:02d}:00  ({_peak_cnt} rides)")
print(f"    Top 3 busiest hours across the week: {[f'{h:02d}:00' for h in _busiest_hours]}")
print(f"    Chart saved → ride_volume_heatmap.png ✅")
