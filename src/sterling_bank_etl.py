import pandas as pd
import numpy as np

def load_sterling_star_schema(data_dir='data/raw'):
    """Loads, audits, cleans, and joins the 7-table Sterling Trust Bank Star Schema."""
    bc = pd.read_csv(f'{data_dir}/Bank_Churn.csv')
    ci = pd.read_csv(f'{data_dir}/CustomerInfo.csv')
    geo = pd.read_excel(f'{data_dir}/Geography.xlsx', sheet_name='Sheet1')
    act = pd.read_excel(f'{data_dir}/ActiveCustomer.xlsx', sheet_name='ActiveCustomer')
    cc = pd.read_excel(f'{data_dir}/CreditCard.xlsx', sheet_name='Sheet1')
    ext = pd.read_excel(f'{data_dir}/ExitCustomer.xlsx', sheet_name='Sheet1')
    gen = pd.read_excel(f'{data_dir}/Gender.xlsx', sheet_name='Sheet1')

    # Clean & standardize
    bc = bc.drop_duplicates(subset='CustomerId', keep='first').copy()
    ci = ci.drop_duplicates(subset='CustomerId', keep='first').copy()
    ci['Surname'] = ci['Surname'].astype(str).str.strip()
    ci['HasEncodingArtifact'] = ci['Surname'].str.contains(r'\?', regex=True)

    # Parse DD-MM-YYYY Bank DOJ & build Date attributes
    bc['Bank_DOJ'] = pd.to_datetime(bc['Bank DOJ'], format='%d-%m-%Y', errors='raise')
    bc['DOJ_Year'] = bc['Bank_DOJ'].dt.year
    bc['DOJ_Month_Num'] = bc['Bank_DOJ'].dt.month
    bc['DOJ_Month'] = bc['Bank_DOJ'].dt.strftime('%b')
    bc['DOJ_YM'] = bc['Bank_DOJ'].dt.to_period('M').astype(str)

    # Standardize CreditCard casing to Title Case
    cc['Category'] = cc['Category'].astype(str).str.strip().str.title()

    # Build Star Schema Denormalized Master Table (for analysis & verification)
    master = (bc
        .merge(ci, on='CustomerId', how='left')
        .merge(geo, on='GeographyID', how='left')
        .merge(gen, on='GenderID', how='left')
        .merge(cc, left_on='HasCrCard', right_on='CreditID', how='left')
        .merge(act, left_on='IsActiveMember', right_on='ActiveID', how='left')
        .merge(ext, left_on='Exited', right_on='ExitID', how='left')
    )

    # Feature engineering for segmentation
    master['AgeGroup'] = pd.cut(
        master['Age'],
        bins=[17, 29, 39, 49, 59, 100],
        labels=['18-29', '30-39', '40-49', '50-59', '60+']
    )
    master['CreditTier'] = pd.cut(
        master['CreditScore'],
        bins=[0, 579, 669, 739, 799, 900],
        labels=['Poor (<580)', 'Fair (580-669)', 'Good (670-739)', 'Very Good (740-799)', 'Excellent (800+)']
    )
    master['BalanceTier'] = pd.cut(
        master['Balance'],
        bins=[-1, 0, 50000, 100000, 150000, 300000],
        labels=['Zero Balance', '1 - 50K', '50K - 100K', '100K - 150K', '150K+']
    )

    # Dedicated Date Table (2016-01-01 to 2019-12-31)
    date_rng = pd.date_range(bc['Bank_DOJ'].min(), bc['Bank_DOJ'].max(), freq='D')
    dim_date = pd.DataFrame({
        'Date': date_rng,
        'Year': date_rng.year,
        'Quarter': 'Q' + date_rng.quarter.astype(str),
        'MonthNum': date_rng.month,
        'MonthName': date_rng.strftime('%B'),
        'MonthShort': date_rng.strftime('%b'),
        'YearMonth': date_rng.strftime('%Y-%m')
    })

    return {
        'master': master,
        'fact_bank_churn': bc,
        'dim_customer_info': ci,
        'dim_geography': geo,
        'dim_gender': gen,
        'dim_credit_card': cc,
        'dim_active_customer': act,
        'dim_exit_customer': ext,
        'dim_date': dim_date
    }
