# 🚖 Uber–Rapido Data Engineering Pipeline
Python ETL Streamlit License

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![ETL](https://img.shields.io/badge/Data%20Pipeline-ETL-green)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-red?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-yellow)

An **end-to-end Data Engineering project** that simulates a ride-hailing analytics platform like **Uber and Rapido**.

This project demonstrates a **complete data pipeline** including:

✔ Synthetic Data Generation  
✔ Extract → Transform → Load (ETL) Pipeline  
✔ Data Quality Monitoring  
✔ KPI Analytics  
✔ Interactive Dashboard  

---

# 📊 Dashboard Preview

## Main Dashboard

<p align="center">
<img src="images/MainDashboard.png" width="900">
</p>

---

## Ride Demand Heatmap & Cancellation Analysis

<p align="center">
<img src="images/cancellation Rate by user and Rider demand.png" width="900">
</p>

---

## Driver Performance & Platform Distribution

<p align="center">
<img src="images/Plateformdistribution and Driver performance.png" width="900">
</p>

---

## Revenue Analytics

<p align="center">
<img src="images/revenue by City and monthly revenue.png" width="900">
</p>


# ⚙️ Data Pipeline Architecture
    Synthetic Data Generator
            │
            ▼
        Extract
            │
            ▼
       Transform
            │
            ▼
          Load
            │
            ▼
  Analytics + Dashboard

  
This architecture simulates a **real-world ride-hailing analytics pipeline** used in production data platforms.

---

## 📁 Project Structure

```
uber-rapido-data-engineering-pipeline
│
├── extract.py                # Extract stage
├── transform.py              # Data transformation
├── load.py                   # Load clean dataset
├── run_pipeline.py           # Runs the ETL pipeline
│
├── dashboard.py              # Streamlit analytics dashboard
│
├── kpi_summary.py
├── revenue_trends.py
├── ride_volume_heatmap.py
├── surge_pricing_impact.py
├── driver_performance.py
├── cancellation_analysis.py
├── top_cities.py
│
├── raw_rides.csv
├── transformed_rides.csv
├── clean_rides.csv
│
├── images
│   ├── MainDashboard.png
│   ├── Plateformdistribution and Driver performance.png
│   ├── cancellation Rate by user and Rider demand.png
│   └── revenue by City and monthly revenue.png
│
├── requirements.txt
└── README.md
```
# 📊 Business Insights Generated

The analytics pipeline generates important business insights such as:

📍 Total rides  
📍 Platform performance (Uber vs Rapido)  
📍 City-level revenue analytics  
📍 Ride demand patterns  
📍 Surge pricing impact  
📍 Driver performance analysis  
📍 Cancellation and no-show patterns  

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|--------|
| 🐍 Python | Core programming |
| 🐼 Pandas | Data processing |
| 🔢 NumPy | Numerical analysis |
| 📊 Plotly | Interactive charts |
| ⚡ Streamlit | Dashboard |
| 🗂 Git | Version control |
| 🌐 GitHub | Project hosting |

---
## ▶️ Run the ETL Pipeline

Run the complete **Extract → Transform → Load pipeline**

```bash
python run_pipeline.py
```

This will execute:

- Extract stage
- Transform stage
- Load stage
- Data quality checks
- KPI generation

---

## 📊 Run the Dashboard

Launch the interactive analytics dashboard:

```bash
streamlit run dashboard.py
```

Then open in your browser:

```
http://localhost:8501
```

The dashboard provides:

✔ ETL pipeline monitoring  
✔ Data quality insights  
✔ Business KPIs  
✔ Ride demand heatmap  
✔ Revenue analytics  
✔ Driver performance metrics


Uber–Rapido Data Engineering Pipeline Architecture

                ┌─────────────────────────┐
                │   Synthetic Ride Data   │
                │     raw_rides.csv       │
                └─────────────┬───────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │      Extract Layer      │
                 │       extract.py        │
                 └─────────────┬───────────┘
                               │
                               ▼
                 ┌─────────────────────────┐
                 │    Transform Layer      │
                 │      transform.py       │
                 │                         │
                 │ Feature Engineering     │
                 │ Data Cleaning           │
                 │ Anomaly Detection       │
                 └─────────────┬───────────┘
                               │
                               ▼
                 ┌─────────────────────────┐
                 │        Load Layer       │
                 │        load.py          │
                 │                         │
                 │ clean_rides.csv        │
                 └─────────────┬───────────┘
                               │
                               ▼
           ┌─────────────────────────────────────┐
           │        Analytics Processing         │
           │                                     │
           │ revenue_trends.py                   │
           │ driver_performance.py               │
           │ ride_volume_heatmap.py              │
           │ cancellation_analysis.py            │
           │ surge_pricing_impact.py             │
           │ top_cities.py                       │
           └─────────────┬───────────────────────┘
                         │
                         ▼
             ┌─────────────────────────────┐
             │      Streamlit Dashboard    │
             │        dashboard.py         │
             │                             │
             │  KPI Monitoring             │
             │  Revenue Analytics          │
             │  Driver Performance         │
             │  Ride Demand Heatmap        │
             │  Cancellation Analysis      │
             └─────────────────────────────┘



---

## 👨‍💻 Author

**Rohit Bhesurwar**



---

