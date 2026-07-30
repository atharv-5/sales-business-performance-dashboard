# 📊 Sales & Business Performance Dashboard

An end-to-end data analytics project featuring an **ETL pipeline in Python**, database querying in **PostgreSQL**, and an interactive dashboard built in **Power BI**.

---

## 💡 Executive Business Insights Summary

* **Total Revenue Generated:** **$2,297,200.86** across **4,922 orders** and **793 unique customers**.
* **Average Delivery SLA:** **3.96 days** from order placement to shipping.
* **Top Performing Region:** **West Region** led total sales with **$710,220 (31.4%)**, followed by **East Region ($669,520)**.
* **Top Category by Revenue:** **Technology** generated the highest sales volume (**$836,154**), followed by **Furniture ($741,999)** and **Office Supplies ($719,047)**.

---

## 📸 Dashboard Preview

![Power BI Sales & Business Performance Dashboard](dashboard_preview.png)

---

## 🛠️ Project Architecture & Tech Stack

* **Language:** Python (`pandas`, `sqlalchemy`, `psycopg2-binary`)
* **Database:** PostgreSQL (pgAdmin 4)
* **Visualization & BI:** Power BI Desktop
* **IDE:** Antigravity IDE / VS Code

---

## 📁 Repository Structure

```
sales-performance-dashboard/
│
├── data/
│   ├── raw/                 # Contains cleaned_superstore_sales.csv
│   └── processed/
│
├── sql/
│   └── queries.sql          # PostgreSQL KPI & segmentation queries
│
├── power_bi/
│   └── sales_dashboard.pbix # Power BI interactive report file
│
├── etl_pipeline.py          # Python ETL Script (Cleans data & loads into PostgreSQL)
└── README.md                # Project documentation & business insights
```

---

## 🚀 How to Run This Project

### 1. Run ETL Pipeline
Ensure PostgreSQL is running locally (`127.0.0.1:5432` / `sales_db`), update your credentials in `etl_pipeline.py`, and run:
```bash
python etl_pipeline.py
```

### 2. Query Database in PostgreSQL
Run the SQL analytical queries from `sql/queries.sql` in pgAdmin to extract executive insights.

### 3. Open & Connect Power BI
Connect Power BI Desktop to PostgreSQL (`127.0.0.1:5432` / `sales_db`), load `sales_data`, and view the interactive dashboard.

