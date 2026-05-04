import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from statsmodels.formula.api import ols
import os

# Set style
plt.style.use('ggplot')
sns.set_palette("viridis")

# Set working directory to script location
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Load data
df = pd.read_csv('data_drug.csv')

# Data Cleaning
# Remove the first index column if it exists (the " " column)
if df.columns[0] == 'Unnamed: 0' or df.columns[0] == '':
    df = df.iloc[:, 1:]

# Convert month to datetime
df['month'] = pd.to_datetime(df['month'])

# Sort by month
df = df.sort_values('month')

# 1. Exploratory Data Analysis (EDA)
print("--- Data Overview ---")
print(df.info())
print("\n--- Summary Statistics ---")
print(df.describe())

# Aggregate monthly sales
monthly_sales = df.groupby('month')['sales'].sum().reset_index()

plt.figure(figsize=(12, 6))
plt.plot(monthly_sales['month'], monthly_sales['sales'], marker='o', color='#2E86AB', linewidth=2)
plt.axvline(pd.to_datetime('2015-06-01'), color='red', linestyle='--', label='Competitor Entry (Mid-2015)')
plt.title('Total Monthly Sales of NZT-48', fontsize=15)
plt.xlabel('Date')
plt.ylabel('Sales ($)')
plt.legend()
plt.tight_layout()
plt.savefig('sales_trend.png')
plt.close()

# 2. Attribution Analysis (Regression Model)
# Goal: Estimate sales attributable to Strategy 1, 2, 3 and Sales Visits
# We use OLS regression to find coefficients

# Fill NaNs with 0 for marketing activities
marketing_cols = ['strategy1', 'strategy2', 'strategy3', 'salesVisit1', 'salesVisit2', 'salesVisit3', 'salesVisit4', 'salesVisit5']
df[marketing_cols] = df[marketing_cols].fillna(0)

# Formula for OLS
# sales ~ strategy1 + strategy2 + strategy3 + salesVisit1 + ... + accSize + accType
# Note: We should normalize or handle categories. For now, a simplified model.
model_df = df.copy()

# Add a binary indicator for post-competitor entry
model_df['post_competitor'] = (model_df['month'] >= '2015-06-01').astype(int)

# Add a time trend (months since start)
start_date = model_df['month'].min()
model_df['trend'] = (model_df['month'].dt.year - start_date.year) * 12 + (model_df['month'].dt.month - start_date.month)

# Add a slope change variable (Interrupted Time Series)
# This measures if the RATE of growth changed after the competitor entered
model_df['trend_post'] = model_df['trend'] * model_df['post_competitor']

# Regression Model
formula = "sales ~ strategy1 + strategy2 + strategy3 + salesVisit1 + salesVisit2 + salesVisit3 + salesVisit4 + salesVisit5 + accSize + trend + post_competitor + trend_post"
results = ols(formula, data=model_df).fit()

print("\n--- Regression Results ---")
print(results.summary())

# 3. Estimating Dollar-Value Attributable
coeffs = results.params
strategies = ['strategy1', 'strategy2', 'strategy3']
attribution = {}

for s in strategies:
    # Attribution = Coefficient * Total Activity
    total_val = model_df[s].sum()
    attributed_sales = coeffs[s] * total_val
    attribution[s] = attributed_sales

print("\n--- Estimated Sales Attributed to Each Strategy ($) ---")
for s, val in attribution.items():
    print(f"{s}: ${val:,.2f}")

# 4. Competitor Impact Analysis
# The coefficient of 'post_competitor' tells us the average change in monthly sales per account after entry
post_comp_coeff = coeffs['post_competitor']
num_accounts = model_df['accID'].nunique()
num_months_post = model_df[model_df['month'] >= '2015-06-01']['month'].nunique()

# Total estimated loss = Coeff * Total Account-Months post-competitor
total_loss = post_comp_coeff * (model_df[model_df['month'] >= '2015-06-01'].shape[0])

print(f"\n--- Competitor Impact Analysis ---")
print(f"Average Impact per Account per Month: ${post_comp_coeff:,.2f}")
print(f"Total Estimated Sales Impact (Loss/Gain): ${total_loss:,.2f}")

# 5. Visualization of Attribution
attr_df = pd.DataFrame(list(attribution.items()), columns=['Strategy', 'Attributed Sales'])
plt.figure(figsize=(10, 6))
sns.barplot(x='Strategy', y='Attributed Sales', data=attr_df, palette='viridis')
plt.title('Total Sales Attributed to Marketing Strategies', fontsize=14)
plt.ylabel('Attributed Sales ($)')
plt.tight_layout()
plt.savefig('attribution_summary.png')
plt.close()

# Export attribution results for Power BI
attr_df.to_csv('attribution_results.csv', index=False)
model_df.to_csv('processed_drug_data.csv', index=False)

print("\nProject Analysis Complete. Deliverables (CSV and Plots) generated.")
