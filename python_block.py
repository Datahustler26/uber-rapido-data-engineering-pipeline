
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)

N = 12000  # 12k records

# ── City & location data ────────────────────────────────────────────────────
cities = ['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai', 'Pune', 'Kolkata', 'Ahmedabad']

city_zones = {
    'Mumbai':     ['Andheri', 'Bandra', 'Dadar', 'Kurla', 'Borivali', 'Thane', 'BKC', 'Colaba', 'Powai', 'Malad'],
    'Delhi':      ['Connaught Place', 'Karol Bagh', 'Lajpat Nagar', 'Rohini', 'Dwarka', 'Saket', 'Noida Sec-18', 'Gurgaon DLF'],
    'Bangalore':  ['Koramangala', 'Whitefield', 'Indiranagar', 'Jayanagar', 'HSR Layout', 'Electronic City', 'Hebbal', 'Marathahalli'],
    'Hyderabad':  ['Hitech City', 'Banjara Hills', 'Madhapur', 'Gachibowli', 'Kukatpally', 'Secunderabad', 'LB Nagar', 'Ameerpet'],
    'Chennai':    ['T. Nagar', 'Anna Nagar', 'Velachery', 'Adyar', 'OMR', 'Porur', 'Tambaram', 'Nungambakkam'],
    'Pune':       ['Hinjewadi', 'Kothrud', 'Wakad', 'Viman Nagar', 'Hadapsar', 'Baner', 'Shivajinagar', 'Aundh'],
    'Kolkata':    ['Park Street', 'Salt Lake', 'Howrah', 'Dum Dum', 'Ballygunge', 'New Town', 'Garia', 'Tollygunge'],
    'Ahmedabad':  ['Navrangpura', 'Vastrapur', 'Bopal', 'SG Highway', 'Maninagar', 'Satellite', 'Chandkheda', 'Prahlad Nagar'],
}

# Platform and ride category weights
platforms         = ['Uber', 'Rapido']
ride_categories   = ['Economy', 'Premium', 'Auto', 'Bike']

# Base fare + per-km rate by category (INR)
category_config = {
    'Economy': {'base': 40,  'rate': 12, 'min_fare': 60},
    'Premium': {'base': 80,  'rate': 22, 'min_fare': 120},
    'Auto':    {'base': 25,  'rate': 8,  'min_fare': 40},
    'Bike':    {'base': 15,  'rate': 5,  'min_fare': 25},
}

# Rapido skews heavily towards Auto/Bike; Uber towards Economy/Premium
platform_cat_weights = {
    'Uber':   [0.45, 0.25, 0.20, 0.10],
    'Rapido': [0.10, 0.05, 0.45, 0.40],
}

payment_methods = ['Cash', 'UPI', 'Card', 'Wallet']
ride_statuses   = ['completed', 'cancelled', 'no-show']

# ── Temporal distribution ───────────────────────────────────────────────────
start_date = datetime(2024, 1, 1)
end_date   = datetime(2024, 12, 31)
date_range_days = (end_date - start_date).days

def random_ride_start():
    day_offset = random.randint(0, date_range_days)
    base = start_date + timedelta(days=day_offset)
    # Peak hours: 7-10am, 5-9pm; off-peak: 11pm-5am is rare
    hour_weights = [1,1,1,1,1,2, 4,8,10,8,6,5, 5,5,6,5,5,7, 10,12,9,6,4,2]
    hour = random.choices(range(24), weights=hour_weights, k=1)[0]
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    return base.replace(hour=hour, minute=minute, second=second)

# ── ID generators ───────────────────────────────────────────────────────────
def make_id(prefix, n, total):
    return [f"{prefix}{str(i).zfill(len(str(total)))}" for i in range(1, n+1)]

ride_ids   = make_id("RIDE", N, N)
driver_ids = make_id("DRV", 2000, 2000)   # ~6 rides per driver on avg
rider_ids  = make_id("RDR", 5000, 5000)   # ~2.4 rides per rider on avg

# ── Build records ───────────────────────────────────────────────────────────
records = []

for i in range(N):
    ride_id  = ride_ids[i]
    platform = random.choices(platforms, weights=[0.55, 0.45])[0]
    city     = random.choices(cities, weights=[20,18,15,12,10,10,8,7])[0]

    zones        = city_zones[city]
    pickup_loc   = random.choice(zones)
    dropoff_loc  = random.choice([z for z in zones if z != pickup_loc])

    cat_weights  = platform_cat_weights[platform]
    category     = random.choices(ride_categories, weights=cat_weights)[0]

    # Distance: Bike/Auto shorter trips; Economy/Premium longer
    dist_params = {'Economy': (8, 5), 'Premium': (15, 8), 'Auto': (5, 3), 'Bike': (3, 2)}
    mu, sigma = dist_params[category]
    distance_km = round(max(0.5, np.random.normal(mu, sigma)), 2)

    # Surge multiplier — peaks during rush hours; modelled independently
    surge_prob = [1.0, 1.1, 1.2, 1.3, 1.5, 2.0]
    surge_w    = [55, 20, 12, 7, 4, 2]
    surge_multiplier = random.choices(surge_prob, weights=surge_w)[0]

    cfg = category_config[category]
    fare_amount = round(
        max(cfg['min_fare'], (cfg['base'] + distance_km * cfg['rate']) * surge_multiplier),
        2
    )

    ride_start = random_ride_start()
    # Ride duration: ~2 min/km + base 5 mins, some variance
    duration_mins = max(3, distance_km * 2 + 5 + np.random.normal(0, 3))
    ride_end = ride_start + timedelta(minutes=duration_mins)

    # Ride status: higher cancellation in late night / no-shows rare
    hour = ride_start.hour
    if 23 <= hour or hour <= 4:
        status_w = [70, 22, 8]
    else:
        status_w = [85, 12, 3]
    ride_status = random.choices(ride_statuses, weights=status_w)[0]

    # Ratings — only for completed rides; cancelled/no-show get NaN
    if ride_status == 'completed':
        driver_rating = round(np.clip(np.random.normal(4.3, 0.5), 1, 5), 1)
        rider_rating  = round(np.clip(np.random.normal(4.5, 0.4), 1, 5), 1)
    else:
        driver_rating = np.nan
        rider_rating  = np.nan

    # Payment method weights (Cash less common on Uber; more on Rapido)
    if platform == 'Uber':
        pay_w = [10, 50, 25, 15]
    else:
        pay_w = [30, 40, 10, 20]
    payment_method = random.choices(payment_methods, weights=pay_w)[0]

    # For cancelled/no-show, zero out fare
    if ride_status != 'completed':
        fare_amount = 0.0
        ride_end    = ride_start  # no actual trip

    records.append({
        'ride_id':          ride_id,
        'platform':         platform,
        'driver_id':        random.choice(driver_ids),
        'rider_id':         random.choice(rider_ids),
        'city':             city,
        'pickup_location':  pickup_loc,
        'dropoff_location': dropoff_loc,
        'ride_start_time':  ride_start,
        'ride_end_time':    ride_end,
        'distance_km':      distance_km,
        'fare_amount':      fare_amount,
        'surge_multiplier': surge_multiplier,
        'payment_method':   payment_method,
        'ride_status':      ride_status,
        'driver_rating':    driver_rating,
        'rider_rating':     rider_rating,
        'ride_category':    category,
    })

rides_df = pd.DataFrame(records)

# ── Validation summary ───────────────────────────────────────────────────────
print("=" * 55)
print(f"  Uber/Rapido Synthetic Dataset — {len(rides_df):,} records")
print("=" * 55)

print(f"\n{'Field':<22} {'Non-null':>8}  {'Dtype':<15}")
print("-" * 48)
for col in rides_df.columns:
    nn = rides_df[col].notna().sum()
    print(f"  {col:<20} {nn:>8,}  {str(rides_df[col].dtype):<15}")

print("\n── Platform split ──────────────────────────────")
print(rides_df['platform'].value_counts().to_string())

print("\n── Ride Status ─────────────────────────────────")
print(rides_df['ride_status'].value_counts().to_string())

print("\n── Category × Platform ─────────────────────────")
print(rides_df.groupby(['platform','ride_category']).size().unstack(fill_value=0).to_string())

print("\n── Fare stats (completed rides only, INR) ──────")
completed = rides_df[rides_df['ride_status'] == 'completed']
print(completed['fare_amount'].describe().round(2).to_string())

print("\n── Distance stats (km) ─────────────────────────")
print(rides_df['distance_km'].describe().round(2).to_string())

print("\n── Avg Driver Rating by Platform ───────────────")
print(rides_df.groupby('platform')['driver_rating'].mean().round(3).to_string())

print("\n── Payment Method ──────────────────────────────")
print(rides_df['payment_method'].value_counts().to_string())

print("\n── City Distribution ───────────────────────────")
print(rides_df['city'].value_counts().to_string())

print("\n── Date Range ──────────────────────────────────")
print(f"  From : {rides_df['ride_start_time'].min()}")
print(f"  To   : {rides_df['ride_start_time'].max()}")
print("=" * 55)
print("✅  rides_df is ready for downstream analysis.")


