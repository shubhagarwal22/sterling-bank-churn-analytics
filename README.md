# Sterling Trust Bank — Customer Churn & Retention Analytics

![Power BI](https://img.shields.io/badge/Power%20BI-Star%20Schema%20%26%20DAX-F2C811?logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-Analytics%20Workbook-217346?logo=microsoftexcel&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Relational **7-table Star Schema** banking churn & retention analytics project across **10,000 customers** (2016–2019 onboarding cohorts), pairing a validated Python ETL pipeline with a Power BI 4-page executive dashboard blueprint, verified DAX measures, and an Excel summary workbook.

---

## Executive KPI Summary

| KPI | Verified Value | Diagnostic Context |
|---|---:|---|
| **Total Customers** | **10,000** | 2016–2019 `Bank DOJ` cohorts |
| **Total Exited Customers** | **2,037** | **20.37%** overall churn rate |
| **Total Retained Customers** | **7,963** | **79.63%** overall retention rate |
| **Average Tenure (Exited vs Retained)** | **4.87 vs 4.86 yrs** | Tenure alone does not reduce churn |
| **Total Bank Deposits (Balance)** | **764.86M** | Portfolio balance across all accounts |
| **Deposits Lost to Churn** | **185.59M (24.26%)** | Disproportionately high-balance exits (91,109 vs 72,745 avg) |

---

## Star Schema Architecture

```text
                        ┌──────────────────────┐
                        │    Dim_Date (Date)   │
                        └──────────┬───────────┘
                                   │ 1:*
┌──────────────────┐    ┌──────────▼───────────┐    ┌──────────────────────┐
│ CustomerInfo (1) ├────┤   Bank_Churn (Fact)  ├────┤   Geography (*:1)    │
└──────────────────┘    │     10,000 rows      │    └──────────────────────┘
┌──────────────────┐    │                      │    ┌──────────────────────┐
│  Gender (*:1)    ├────┤  Balance · Products  ├────┤  CreditCard (*:1)    │
└──────────────────┘    │  Tenure · Age · DOJ  │    └──────────────────────┘
                        └────┬────────────┬────┘
                    ┌────────▼────┐  ┌────▼──────────────┐
                    │ExitCustomer │  │  ActiveCustomer   │
                    └─────────────┘  └───────────────────┘
```

*Data quality audit:* 0 nulls, 0 duplicate `CustomerId`s, 0 orphan foreign keys; **92 surnames** flagged with `?` encoding artifacts for UTF-8 remediation; `CreditCard.xlsx` labels standardized to Title Case; `Bank DOJ` parsed from `DD-MM-YYYY` text into Date keys.

---

## Repository Structure

```text
sterling-bank-churn-analytics/
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── data/
│   ├── README.md                                  # Star Schema dictionary
│   └── raw/                                       # 7 source CSV & XLSX tables
├── src/
│   ├── sterling_bank_etl.py                       # Star Schema ETL & validation module
│   └── sterling_bank_analysis.py                  # KPI verification & chart generator
├── powerbi/
│   ├── measures.dax                               # Copy-paste DAX measures
│   └── dashboard_build_guide.md                   # 4-page Power BI wireframe & setup
└── outputs/
    ├── Sterling_Trust_Bank_Analytics_Workbook.xlsx # Pre-verified tables & Dim_Date
    ├── kpi_summary.json                           # Verified KPI summary JSON
    └── charts/                                    # 5 publication-ready PNG charts
```

---

## Key Visual Findings

### 1. Geography & Gender Matrix
![Churn by Geography and Gender](outputs/charts/01_churn_by_geography_gender.png)
* **Germany** posts **32.44% churn** — roughly 2x France (16.15%) and Spain (16.67%) — driving **97.97M** in lost deposits (over half of total deposit churn).

### 2. The Product Count Cliff
![Product Count Churn Cliff](outputs/charts/02_product_count_churn_cliff.png)
* **2 products** is the retention sweet spot (**7.58% churn**), while **3–4 product accounts** hit an **85.89% exit cliff** (possible fee friction or cross-sell mismatch).

### 3. Age Curve Risk Peak
![Churn by Age Group](outputs/charts/03_churn_by_age_group.png)
* Churn spikes sharply in mid-life, peaking at **56.04% for ages 50–59**.

### 4. Account Activity Multiplier
![Active vs Inactive Deposits](outputs/charts/04_active_vs_inactive_deposits.png)
* **Inactive Members** churn at **26.85%** vs **14.27%** for **Active Members**.

### 5. Monthly Churn & Retention Trend
![Monthly Churn vs Retention Trend](outputs/charts/05_monthly_churn_retention_trend.png)

---

## How to Run & Rebuild Dashboard

```bash
git clone https://github.com/shubhagarwal22/sterling-bank-churn-analytics.git
cd sterling-bank-churn-analytics
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/sterling_bank_analysis.py
```

To rebuild the `.pbix` report in Power BI Desktop, load all 7 files from `data/raw/` plus `Dim_Date` from `outputs/Sterling_Trust_Bank_Analytics_Workbook.xlsx`, follow `powerbi/dashboard_build_guide.md`, and paste the measures from `powerbi/measures.dax`.

---

## Author

**Shubh Agarwal** — MIS & Data Analyst | Ghaziabad, UP  
Email: shubhagarwal.agarwal@gmail.com | LinkedIn: [linkedin.com/in/shubh-agarwal](https://linkedin.com/in/shubh-agarwal)
