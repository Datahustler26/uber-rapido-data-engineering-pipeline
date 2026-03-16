import pandas as pd
import numpy as np
from transform import transformed_rides

# ── LOAD PHASE ─────────────────────────────────────────────

# create final dataset
clean_rides = transformed_rides.copy()

# enforce correct datatypes
clean_rides['ride_start_time'] = pd.to_datetime(clean_rides['ride_start_time'])
clean_rides['ride_end_time'] = pd.to_datetime(clean_rides['ride_end_time'])
clean_rides['week_number'] = clean_rides['week_number'].astype(int)
clean_rides['is_surge'] = clean_rides['is_surge'].astype(int)

# ordered category
tod_order = pd.CategoricalDtype(
    categories=['Morning','Afternoon','Evening','Night'],
    ordered=True
)

clean_rides['time_of_day'] = clean_rides['time_of_day'].astype(tod_order)

# ── SAVE FINAL DATASET ─────────────────────────────────────

clean_rides.to_csv("clean_rides.csv", index=False)

# ── DATA QUALITY REPORT ────────────────────────────────────

print("="*60)
print("ETL PIPELINE · LOAD PHASE")
print("="*60)

total_rows = len(clean_rides)

clean_count = (clean_rides['has_anomaly'] == 0).sum()
anom_count = (clean_rides['has_anomaly'] == 1).sum()

print("Total rows:", total_rows)
print("Clean rows:", clean_count)
print("Anomalous rows:", anom_count)

print("\nRide Status Distribution")
print(clean_rides['ride_status'].value_counts())

print("\nNull values")
print(clean_rides.isnull().sum())

print("\nPlatform Distribution")
print(clean_rides['platform'].value_counts())

print("\nCity Distribution")
print(clean_rides['city'].value_counts())

print("\nTime of Day Distribution")
print(clean_rides['time_of_day'].value_counts())

print("="*60)
print("LOAD COMPLETED")
print("Final dataset saved as clean_rides.csv")
print("="*60)