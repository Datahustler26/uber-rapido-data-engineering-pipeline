# run_pipeline.py
# Master script to run the entire Uber–Rapido analytics pipeline

print("="*70)
print("🚀 UBER–RAPIDO DATA ANALYTICS PIPELINE STARTED")
print("="*70)

# 1️⃣ Generate Synthetic Dataset
print("\n[1/8] Generating synthetic ride dataset...")
import python_block
print("✅ Dataset generated\n")

# 2️⃣ Extract Phase
print("[2/8] Running Extract phase...")
import extract
print("✅ Extract completed\n")

# 3️⃣ Transform Phase
print("[3/8] Running Transform phase...")
import transform
print("✅ Transform completed\n")

# 4️⃣ Load Phase
print("[4/8] Running Load phase...")
import load
print("✅ Load completed\n")

# 5️⃣ KPI Summary
print("[5/8] Computing KPI metrics...")
import kpi_summary
print("✅ KPI metrics generated\n")

# 6️⃣ Revenue Trends
print("[6/8] Generating revenue trends chart...")
import revenue_trends
print("✅ revenue_trends.png created\n")

# 7️⃣ Ride Volume Heatmap
print("[7/8] Generating ride volume heatmap...")
import ride_volume_heatmap
print("✅ ride_volume_heatmap.png created\n")

# 8️⃣ Additional Analytics
print("[8/8] Running advanced analytics...")

import top_cities
import surge_pricing_impact
import driver_performance
import cancellation_analysis

print("✅ Advanced analytics completed\n")

print("="*70)
print("🎉 PIPELINE COMPLETED SUCCESSFULLY")
print("="*70)

print("\nGenerated charts:")
print("• revenue_trends.png")
print("• ride_volume_heatmap.png")
print("• top_cities_rides.png")
print("• top_cities_revenue.png")
print("• surge_volume.png")
print("• surge_fare.png")
print("• driver_ratings.png")
print("• driver_scatter.png")
print("• cancel_by_platform.png")
print("• cancel_by_city.png")
print("• cancel_by_time.png")