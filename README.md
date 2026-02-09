# ☕ Automated Cafe Sales Analytics (End-to-End)

## 📌 Project Overview
This project is a **production-style end-to-end data analytics system** that simulates how Data Analysts work with real-world, messy business data.

The objective is to transform raw cafe sales data into **reliable, insight-driven dashboards** while maintaining **data quality, transparency, and scalability**.

---

## 🎯 Business Problem
A café business wants to understand:
- Which **weekdays generate the most revenue**
- How revenue is distributed across **locations**
- Which **menu items perform best**
- **Customer payment preferences**
- Overall **data quality and reliability**

However, the raw dataset contains:
- Missing values
- Invalid numeric entries
- Incorrect data types
- Inconsistent categorical labels (`UNKNOWN`, `ERROR`)

---

## 🧱 Dataset Information
- **Dataset Name:** Dirty Cafe Sales  
- **Total Rows:** ~10,000  
- **Key Columns:**
  - Transaction ID  
  - Transaction Date  
  - Item Name  
  - Quantity  
  - Price per Unit  
  - Total Amount  
  - Payment Method  
  - Location  

---

## 🏗️ Project Architecture
This layered design ensures automation, scalability, and easy maintenance.

---

## ⚙️ Automated Python Pipeline
The pipeline is modular and production-inspired.

### Key Components
- **Data Loader**
  - Loads raw CSV
  - Standardizes column names

- **Data Validator**
  - Missing value checks
  - Invalid quantity (≤ 0) detection
  - Invalid price and total checks
  - Date parsing validation
  - Transparent validation reporting

- **Data Cleaner**
  - Numeric type conversions
  - Removal of invalid records
  - Standardization of categorical values
  - Controlled handling of `UNKNOWN` / `ERROR`

- **Metric Generator**
  - Centralized KPI computation
  - Reusable business logic

- **Pipeline Orchestration**
  - Single-command execution
  - End-to-end automation

---

## 🧮 SQL Analytics (MySQL)
Cleaned data is loaded into MySQL for structured analysis.

### SQL Views Created
- Revenue by weekday  
- Revenue by location  
- Revenue by item  
- Revenue by payment method  

SQL views ensure reusability and industry-standard analytics practices.

---

## 📊 Power BI Dashboard
The Power BI dashboard provides a **business-ready view** of cafe performance.

### Key KPIs & Visuals
- Total Revenue  
- Total Transactions  
- Number of Locations  
- Number of Items  
- Revenue by Weekday (Monday–Sunday)  
- Revenue by Location  
- Top Revenue-Generating Items  
- Payment Method Distribution  
- Data Quality Indicators  

The dashboard is interactive with slicers for deeper analysis.

---

## 🧠 Key Learnings
- Handling **real-world dirty data**
- Designing **modular analytics pipelines**
- Writing **reusable SQL analytics**
- Building **executive-ready dashboards**
- Maintaining **data quality transparency**
- Translating business questions into analysis

---

## 🛠️ Tools & Technologies
- Python (Pandas, NumPy)
- MySQL
- SQL Views
- Power BI
- Git & GitHub
- Microsoft Excel

---

## 🚀 Why This Project Matters
This project mirrors how analytics teams work in real production environments:
- Automated workflows
- Data validation before analysis
- Clean separation between processing and visualization
- Business-focused insights, not just charts
