import pandas as pd
import numpy as np
from load import clean_rides

# ── KPI SUMMARY ─────────────────────────────────────────────

_cr = clean_rides.copy()
_completed = _cr[_cr['ride_status'] == 'completed']
_total = len(_cr)

# ── Core KPIs ───────────────────────────────────────────────

total_revenue = _completed['fare_amount'].sum()
avg_fare = _completed['fare_amount'].mean()

surge_rate = (_cr['is_surge'].sum() / _total) * 100
cancellation_rate = (_cr['ride_status'] == 'cancelled').sum() / _total * 100
no_show_rate = (_cr['ride_status'] == 'no-show').sum() / _total * 100

completion_rate = len(_completed) / _total * 100

avg_driver_rating = _completed.loc[_completed['driver_rating'] > 0, 'driver_rating'].mean()
avg_rider_rating = _completed.loc[_completed['rider_rating'] > 0, 'rider_rating'].mean()

avg_trip_dist = _completed['distance_km'].mean()
avg_duration = _completed['ride_duration_mins'].mean()
avg_rev_per_km = _completed['revenue_per_km'].mean()

# ── Platform Analysis ───────────────────────────────────────

platform_revenue = _completed.groupby('platform')['fare_amount'].sum()
platform_rides = _cr.groupby('platform').size()

# ── OUTPUT ──────────────────────────────────────────────────

print("="*65)
print("RIDE-HAILING ANALYTICS - KPI SUMMARY")
print("="*65)

print("\nREVENUE METRICS")
print("Total Revenue:", round(total_revenue,2))
print("Average Fare:", round(avg_fare,2))
print("Average Revenue per km:", round(avg_rev_per_km,2))

print("\nRIDE METRICS")
print("Total Rides:", _total)
print("Completed Rides:", len(_completed))
print("Completion Rate:", round(completion_rate,2),"%")
print("Cancellation Rate:", round(cancellation_rate,2),"%")
print("No Show Rate:", round(no_show_rate,2),"%")

print("\nSURGE METRICS")
print("Surge Rate:", round(surge_rate,2),"%")
print("Total Surge Rides:", int(_cr['is_surge'].sum()))
print("Avg Surge Multiplier:", round(_cr.loc[_cr['is_surge']==1,'surge_multiplier'].mean(),2))

print("\nSERVICE QUALITY")
print("Average Driver Rating:", round(avg_driver_rating,2))
print("Average Rider Rating:", round(avg_rider_rating,2))
print("Average Trip Distance:", round(avg_trip_dist,2),"km")
print("Average Ride Duration:", round(avg_duration,2),"mins")

print("\nPLATFORM DISTRIBUTION")
print(platform_rides)

print("\nPLATFORM REVENUE")
print(platform_revenue)

print("\nTOP 5 CITIES BY REVENUE")
print(_completed.groupby('city')['fare_amount'].sum().sort_values(ascending=False).head(5))

print("\nKPI SUMMARY COMPLETED")
print("="*65)