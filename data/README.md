# Sterling Trust Bank — Star Schema Dataset Dictionary

All 7 relational source tables are stored in `data/raw/` (2016–2019 `Bank DOJ` cohorts, zero missing values, zero orphan keys).

| File | Table Type | Key Column | Description |
|---|---|---|---|
| `Bank_Churn.csv` | Fact Table | `CustomerId` | 10,000 customer banking accounts, balances, credit scores, tenure, product counts & churn flag |
| `CustomerInfo.csv` | Dimension (`1:1`) | `CustomerId` | Customer surnames (92 rows flagged with `?` encoding artifacts) |
| `Geography.xlsx` | Dimension (`*:1`) | `GeographyID` | France, Spain, Germany lookup |
| `Gender.xlsx` | Dimension (`*:1`) | `GenderID` | Male / Female lookup |
| `CreditCard.xlsx` | Dimension (`*:1`) | `CreditID` | Credit card holder status lookup (standardized to Title Case) |
| `ActiveCustomer.xlsx` | Dimension (`*:1`) | `ActiveID` | Active / Inactive Member lookup |
| `ExitCustomer.xlsx` | Dimension (`*:1`) | `ExitID` | Exit / Retain status lookup |
