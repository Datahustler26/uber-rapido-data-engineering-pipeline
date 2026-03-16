import pandas as pd
import numpy as np

# Load dataset
rides_data = pd.read_csv("rides_data.csv")

# Convert date column
rides_data['ride_start_time'] = pd.to_datetime(rides_data['ride_start_time'])

# Extract phase
raw_rides = rides_data.copy()
rides_data.head()
rides_data.info()
rides_data.describe()

print("Extract phase completed")
print("Total rows:", len(raw_rides))