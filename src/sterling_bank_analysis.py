"""
Sterling Trust Bank — Customer Churn & Retention Analytics Pipeline
Run from repository root:
    python src/sterling_bank_analysis.py
"""
import os
import sys
import json
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from sterling_bank_etl import load_sterling_star_schema

OUT_DIR = 'outputs'
CHART_DIR = os.path.join(OUT_DIR, 'charts')
os.makedirs(CHART_DIR, exist_ok=True)

NAVY = '#1B365D'
TEAL = '#008080'
CORAL = '#D9534F'
AMBER = '#E69F00'
SLATE = '#64748B'

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.edgecolor': '#CBD5E1',
    'axes.linewidth': 0.8,
    'axes.facecolor': 'white',
    'figure.facecolor': 'white',
    'grid.color': '#E2E8F0',
    'grid.linestyle': '--',
    'grid.linewidth': 0.6,
})


def main():
    d = load_sterling_star_schema(os.path.join('data', 'raw'))
    df = d['master']

    total_cust = len(df)
    exited_cust = int((df['Exited'] == 1).sum())
    retained_cust = int((df['Exited'] == 0).sum())
    churn_rate = exited_cust / total_cust * 100
    retention_rate = retained_cust / total_cust * 100
    total_bal = df['Balance'].sum()
    exited_bal = df.loc[df['Exited'] == 1, 'Balance'].sum()
    avg_bal_exit = df.loc[df['Exited'] == 1, 'Balance'].mean()
    avg_bal_ret = df.loc[df['Exited'] == 0, 'Balance'].mean()

    # --- Chart 1: Churn Rate by Geography & Gender ---
    geo_gen = df.groupby(['GeographyLocation', 'GenderCategory'])['Exited'].mean().unstack() * 100
    x = np.arange(len(geo_gen.index))
    w = 0.34
    fig, ax = plt.subplots(figsize=(8.8, 4.8))
    b1 = ax.bar(x - w/2, geo_gen['Female'], w, color=CORAL, label='Female')
    b2 = ax.bar(x + w/2, geo_gen['Male'], w, color=NAVY, label='Male')
    for bars in (b1, b2):
        for bar in bars:
            val = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2, val + 0.8, f'{val:.2f}%',
                    ha='center', fontsize=8.8, fontweight='bold', color='#1E293B')
    ax.set_xticks(x)
    ax.set_xticklabels(geo_gen.index, fontsize=10, fontweight='bold')
    ax.set_ylabel('Churn Rate (%)', fontsize=10, fontweight='bold')
    ax.set_ylim(0, 45)
    ax.set_title('Churn Rate by Geography & Gender (Germany = ~2x France/Spain)',
                 fontsize=12, fontweight='bold', color=NAVY, pad=12)
    ax.legend(frameon=True, fontsize=9)
    ax.grid(axis='y', alpha=0.6)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, '01_churn_by_geography_gender.png'), dpi=160)
    plt.close()

    # --- Chart 2: Product Count Churn Cliff ---
    prod = df.groupby('NumOfProducts').agg(
        total=('CustomerId', 'count'),
        churn_pct=('Exited', lambda s: s.mean() * 100)
    )
    fig, ax = plt.subplots(figsize=(8.8, 4.8))
    colors_p = [AMBER, TEAL, CORAL, '#7F1D1D']
    bars = ax.bar([f"{i} Product{'s' if i > 1 else ''}\n(n={prod.loc[i, 'total']:,})" for i in prod.index],
                  prod['churn_pct'], color=colors_p, width=0.55)
    for bar, val in zip(bars, prod['churn_pct']):
        ax.text(bar.get_x() + bar.get_width()/2, val + 2.0, f'{val:.2f}%',
                ha='center', fontsize=9.5, fontweight='bold', color='#1E293B')
    ax.set_ylabel('Churn Rate (%)', fontsize=10, fontweight='bold')
    ax.set_ylim(0, 115)
    ax.set_title('The Product Count Cliff: Optimal Retention at 2 Products (7.58% Churn)',
                 fontsize=11.5, fontweight='bold', color=NAVY, pad=12)
    ax.grid(axis='y', alpha=0.6)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, '02_product_count_churn_cliff.png'), dpi=160)
    plt.close()

    # --- Chart 3: Churn Rate by Age Group ---
    age_grp = df.groupby('AgeGroup', observed=False).agg(
        total=('CustomerId', 'count'),
        churn_pct=('Exited', lambda s: s.mean() * 100)
    )
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    x = np.arange(len(age_grp))
    bar_colors = [TEAL if v < 15 else (AMBER if v < 35 else CORAL) for v in age_grp['churn_pct']]
    bars = ax.bar(x, age_grp['churn_pct'], color=bar_colors, width=0.56)
    for bar, val in zip(bars, age_grp['churn_pct']):
        ax.text(bar.get_x() + bar.get_width()/2, val + 1.2, f'{val:.2f}%',
                ha='center', fontsize=9, fontweight='bold', color='#1E293B')
    ax.set_xticks(x)
    ax.set_xticklabels([f"{lbl}\n(n={n:,})" for lbl, n in zip(age_grp.index.astype(str), age_grp['total'])], fontsize=9)
    ax.set_ylabel('Churn Rate (%)', fontsize=10, fontweight='bold')
    ax.set_ylim(0, 68)
    ax.set_title('Churn Rate by Age Group — Peak Attrition in Ages 50–59',
                 fontsize=12, fontweight='bold', color=NAVY, pad=12)
    ax.grid(axis='y', alpha=0.6)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, '03_churn_by_age_group.png'), dpi=160)
    plt.close()

    # --- Chart 4: Active vs Inactive Churn & Deposits Lost ---
    act_df = df.groupby('ActiveCategory').agg(
        churn_pct=('Exited', lambda s: s.mean() * 100),
        lost_m=('Balance', lambda s: s[df.loc[s.index, 'Exited'] == 1].sum() / 1e6)
    ).reindex(['Active Member', 'Inactive Member'])

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.4))
    b1 = ax1.bar(act_df.index, act_df['churn_pct'], color=[TEAL, CORAL], width=0.5)
    for bar, val in zip(b1, act_df['churn_pct']):
        ax1.text(bar.get_x() + bar.get_width()/2, val + 0.7, f'{val:.2f}%', ha='center', fontsize=9.5, fontweight='bold')
    ax1.set_title('Churn Rate (%)', fontsize=11, fontweight='bold', color=NAVY)
    ax1.set_ylim(0, 34)
    ax1.grid(axis='y', alpha=0.6)
    ax1.spines['top'].set_visible(False)
    ax1.spines['right'].set_visible(False)

    b2 = ax2.bar(act_df.index, act_df['lost_m'], color=[NAVY, CORAL], width=0.5)
    for bar, val in zip(b2, act_df['lost_m']):
        ax2.text(bar.get_x() + bar.get_width()/2, val + 2.5, f'{val:.2f}M', ha='center', fontsize=9.5, fontweight='bold')
    ax2.set_title('Total Deposits Lost (Balance)', fontsize=11, fontweight='bold', color=NAVY)
    ax2.set_ylim(0, 145)
    ax2.grid(axis='y', alpha=0.6)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)

    fig.suptitle('Impact of Account Activity on Attrition & Deposit Loss', fontsize=12.5, fontweight='bold', color=NAVY, y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, '04_active_vs_inactive_deposits.png'), dpi=160, bbox_inches='tight')
    plt.close()

    # --- Chart 5: Monthly Churn & Retention Rate Trend (by Bank DOJ Month) ---
    monthly = df.groupby(['DOJ_Month_Num', 'DOJ_Month']).agg(
        churn_pct=('Exited', lambda s: s.mean() * 100),
        ret_pct=('Exited', lambda s: (1 - s.mean()) * 100)
    ).reset_index()

    fig, ax1 = plt.subplots(figsize=(10, 4.6))
    x = np.arange(len(monthly))
    ax1.plot(x, monthly['churn_pct'], color=CORAL, marker='o', linewidth=2.2, label='Churn Rate (%)')
    ax1.set_xticks(x)
    ax1.set_xticklabels(monthly['DOJ_Month'], fontsize=9.5)
    ax1.set_ylabel('Churn Rate (%)', fontsize=10, fontweight='bold', color=CORAL)
    ax1.set_ylim(14, 25)
    ax1.tick_params(axis='y', colors=CORAL)
    ax1.grid(axis='y', alpha=0.6)
    ax1.spines['top'].set_visible(False)

    ax2 = ax1.twinx()
    ax2.plot(x, monthly['ret_pct'], color=TEAL, marker='s', linewidth=2.0, linestyle='--', label='Retention Rate (%)')
    ax2.set_ylabel('Retention Rate (%)', fontsize=10, fontweight='bold', color=TEAL)
    ax2.set_ylim(75, 86)
    ax2.tick_params(axis='y', colors=TEAL)
    ax2.spines['top'].set_visible(False)

    l1, lb1 = ax1.get_legend_handles_labels()
    l2, lb2 = ax2.get_legend_handles_labels()
    ax1.legend(l1 + l2, lb1 + lb2, loc='upper right', frameon=True, fontsize=8.5)
    ax1.set_title('Monthly Churn vs Retention Rate Trend (Bank DOJ Cohorts, 2016–2019)',
                  fontsize=11.5, fontweight='bold', color=NAVY, pad=12)
    plt.tight_layout()
    plt.savefig(os.path.join(CHART_DIR, '05_monthly_churn_retention_trend.png'), dpi=160)
    plt.close()

    # Export KPI summary JSON
    de_row = df[df['GeographyLocation'] == 'Germany']
    prod34 = df[df['NumOfProducts'] >= 3]
    age5059 = df[df['AgeGroup'] == '50-59']
    summary = {
        'total_customers': int(total_cust),
        'exited_customers': exited_cust,
        'retained_customers': retained_cust,
        'churn_rate_pct': round(churn_rate, 2),
        'retention_rate_pct': round(retention_rate, 2),
        'avg_tenure_exited': round(df.loc[df['Exited'] == 1, 'Tenure'].mean(), 2),
        'avg_tenure_retained': round(df.loc[df['Exited'] == 0, 'Tenure'].mean(), 2),
        'total_deposits_m': round(total_bal / 1e6, 2),
        'deposits_lost_m': round(exited_bal / 1e6, 2),
        'deposits_lost_share_pct': round(exited_bal / total_bal * 100, 2),
        'avg_bal_exited': round(avg_bal_exit, 2),
        'avg_bal_retained': round(avg_bal_ret, 2),
        'germany_churn_pct': round(de_row['Exited'].mean() * 100, 2),
        'germany_deposits_lost_m': round(de_row.loc[de_row['Exited'] == 1, 'Balance'].sum() / 1e6, 2),
        'age_50_59_churn_pct': round(age5059['Exited'].mean() * 100, 2),
        'prod_3_4_churn_pct': round(prod34['Exited'].mean() * 100, 2),
        'prod_2_churn_pct': round(df.loc[df['NumOfProducts'] == 2, 'Exited'].mean() * 100, 2),
        'inactive_churn_pct': round(df.loc[df['IsActiveMember'] == 0, 'Exited'].mean() * 100, 2),
        'active_churn_pct': round(df.loc[df['IsActiveMember'] == 1, 'Exited'].mean() * 100, 2),
        'encoding_artifact_surnames': int(d['dim_customer_info']['HasEncodingArtifact'].sum()),
    }
    with open(os.path.join(OUT_DIR, 'kpi_summary.json'), 'w') as f:
        json.dump(summary, f, indent=2)

    print("SUCCESS — Sterling Trust Bank analysis & charts generated.")
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
