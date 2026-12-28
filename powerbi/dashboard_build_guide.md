# Power BI 4-Page Dashboard Build Guide

## 1. Star Schema Relationships
Configure these relationships in **Model View**:
* `Bank_Churn[CustomerId]` → `CustomerInfo[CustomerId]` (`1:1`)
* `Bank_Churn[GeographyID]` → `Geography[GeographyID]` (`*:1`)
* `Bank_Churn[GenderID]` → `Gender[GenderID]` (`*:1`)
* `Bank_Churn[HasCrCard]` → `CreditCard[CreditID]` (`*:1`)
* `Bank_Churn[IsActiveMember]` → `ActiveCustomer[ActiveID]` (`*:1`)
* `Bank_Churn[Exited]` → `ExitCustomer[ExitID]` (`*:1`)
* `Bank_Churn[Bank DOJ]` → `Dim_Date[Date]` (`*:1`) — mark `Dim_Date` as Date Table.

## 2. Dashboard Pages & Visuals
* **Page 1 — Customer Churn Overview:** KPI cards (`Total Customers`, `Total Exited`, `Churn Rate %`, `Retention Rate %`, `Avg Tenure Exited`), Line Chart (Monthly Churn Trend), Stacked Bar (Geography × Active/Inactive), Pie Chart (Churn by Gender), Slicers (`Year`, `Month`).
* **Page 2 — Customer Demographics:** Clustered Bar (Exited by Credit Card Category, Year-wise), Stacked Bar (Geography × Credit Card), Pie Chart (Gender distribution), Slicers (`Geography`, `Gender`).
* **Page 3 — Churn Factors Analysis:** Matrix (Churn Rate by Geography × Gender), Clustered Column (Exited vs Retained by Geography), Line Chart (Exited vs Retained by Age), Bar Chart (Avg Tenure Exited vs Retained), Table (Top 10 Exited Customers by Estimated Salary), Slicers (`Credit Card Category`, `Gender`).
* **Page 4 — Retention Analysis:** KPI cards (`Retention Rate %`, `Total Retained Customers`), Line Chart (Monthly Retention Trend), Combo Chart (Retained & Retention Rate by Geography and Gender), Doughnut Charts (Retained by Gender; Exits by Credit Card Category), Slicers (`Year`, `Gender`).

All calculated DAX measures are in `powerbi/measures.dax`, and pre-verified tables plus `Dim_Date` are in `outputs/Sterling_Trust_Bank_Analytics_Workbook.xlsx`.
