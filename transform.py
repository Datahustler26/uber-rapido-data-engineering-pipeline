import pandas as pd
import numpy as np
from extract import raw_rides

# ── TRANSFORM PHASE ─────────────────────────────────────────────

# Create working dataframe
_df = raw_rides.copy()

# Convert datetime columns
_df['ride_start_time'] = pd.to_datetime(_df['ride_start_time'])
_df['ride_end_time'] = pd.to_datetime(_df['ride_end_time'])

# ────────────────────────────────────────────────────────────────
# 1. NULL HANDLING
# ────────────────────────────────────────────────────────────────

_df['driver_rating'] = _df['driver_rating'].fillna(-1.0)
_df['rider_rating'] = _df['rider_rating'].fillna(-1.0)

# ────────────────────────────────────────────────────────────────
# 2. FEATURE ENGINEERING
# ────────────────────────────────────────────────────────────────

# Ride duration
_df['ride_duration_mins'] = (
    (_df['ride_end_time'] - _df['ride_start_time'])
    .dt.total_seconds() / 60
).round(2)

# Revenue per km
_df['revenue_per_km'] = np.where(
    (_df['ride_status'] == 'completed') & (_df['distance_km'] > 0),
    (_df['fare_amount'] / _df['distance_km']).round(2),
    0.0
)

# Time of day bucket
def tod_bucket(hour):
    if 5 <= hour < 12:
        return "Morning"
    elif 12 <= hour < 17:
        return "Afternoon"
    elif 17 <= hour < 21:
        return "Evening"
    else:
        return "Night"

_df['time_of_day'] = _df['ride_start_time'].dt.hour.apply(tod_bucket)

# Surge flag
_df['is_surge'] = (_df['surge_multiplier'] > 1.0).astype(int)

# Day of week
_df['day_of_week'] = _df['ride_start_time'].dt.day_name()

# Week number
_df['week_number'] = _df['ride_start_time'].dt.isocalendar().week.astype(int)

# ────────────────────────────────────────────────────────────────
# 3. DATA QUALITY CHECKS
# ────────────────────────────────────────────────────────────────

# Completed ride with zero fare
_df['flag_zero_fare_completed'] = (
    (_df['ride_status'] == 'completed') & (_df['fare_amount'] <= 0)
).astype(int)

# Completed ride with zero duration
_df['flag_zero_duration_completed'] = (
    (_df['ride_status'] == 'completed') & (_df['ride_duration_mins'] <= 0)
).astype(int)

# Extreme distance
_df['flag_extreme_distance'] = (
    (_df['distance_km'] < 0.3) | (_df['distance_km'] > 100)
).astype(int)

# Fare outlier detection
fare_completed = _df[_df['ride_status'] == 'completed']['fare_amount']

q1 = fare_completed.quantile(0.25)
q3 = fare_completed.quantile(0.75)

iqr = q3 - q1
upper_limit = q3 + 3 * iqr

_df['flag_fare_outlier'] = (
    (_df['ride_status'] == 'completed') & (_df['fare_amount'] > upper_limit)
).astype(int)

# Rating issue detection
_df['flag_bad_rating'] = (
    ((_df['driver_rating'] != -1) & ((_df['driver_rating'] < 1) | (_df['driver_rating'] > 5))) |
    ((_df['rider_rating'] != -1) & ((_df['rider_rating'] < 1) | (_df['rider_rating'] > 5)))
).astype(int)

# Master anomaly flag
flag_cols = [
    'flag_zero_fare_completed',
    'flag_zero_duration_completed',
    'flag_extreme_distance',
    'flag_fare_outlier',
    'flag_bad_rating'
]

_df['has_anomaly'] = _df[flag_cols].any(axis=1).astype(int)

# ────────────────────────────────────────────────────────────────
# OUTPUT
# ────────────────────────────────────────────────────────────────

transformed_rides = _df.copy()

# ── Transform Summary ───────────────────────────────────────────

print("=" * 60)
print(" ETL PIPELINE · TRANSFORM PHASE ")
print("=" * 60)

print("Rows in:", len(raw_rides))
print("Rows out:", len(transformed_rides))
print("Total columns:", len(transformed_rides.columns))

print("\nNew columns added:")
print([
    'ride_duration_mins',
    'revenue_per_km',
    'time_of_day',
    'is_surge',
    'day_of_week',
    'week_number'
])

print("\nAnomaly summary:")

for col in flag_cols + ['has_anomaly']:
    count = transformed_rides[col].sum()
    percent = (count / len(transformed_rides)) * 100
    print(f"{col}: {count} ({percent:.2f}%)")

print("\nSurge rides:", transformed_rides['is_surge'].sum())

print("\nTime of day distribution:")
print(transformed_rides['time_of_day'].value_counts())

print("=" * 60)
print("Transform completed successfully")
print("=" * 60)