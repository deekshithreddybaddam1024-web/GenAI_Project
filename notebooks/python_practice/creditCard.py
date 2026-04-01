import pandas as pd
import numpy as np

df = pd.read_csv("../data/raw/BankChurners.csv")

# Clean data - remove the last two Naive Bayes columns
df = df.iloc[:, :-2]

print("="*70)
print("CREDIT CARD CUSTOMER CHURN ANALYSIS - TOP 3 INSIGHTS")
print("="*70)

# INSIGHT 1: Churn Rate Analysis
print("\n🔥 INSIGHT #1: CUSTOMER CHURN RATE")
print("-" * 50)
churn_rate = df['Attrition_Flag'].value_counts(normalize=True) * 100
print(f"Overall Churn Rate: {churn_rate['Attrited Customer']:.1f}%")
print(f"Retention Rate: {churn_rate['Existing Customer']:.1f}%")
print(f"Total Customers: {len(df):,}")

# INSIGHT 2: Demographics of Churners
print("\n💰 INSIGHT #2: CHURN BY INCOME & AGE")
print("-" * 50)

# Income category churn rates
income_churn = df.groupby('Income_Category')['Attrition_Flag'].value_counts(normalize=True).unstack() * 100
income_churn = income_churn.sort_values('Attrited Customer', ascending=False)
print("Churn Rate by Income Category:")
for idx, row in income_churn.iterrows():
    print(f"  {idx}: {row['Attrited Customer']:.1f}% churn")

# Age group analysis
df['Age_Group'] = pd.cut(df['Customer_Age'], bins=[18, 30, 40, 50, 60, 100],
                        labels=['18-29', '30-39', '40-49', '50-59', '60+'])
age_churn = df.groupby('Age_Group')['Attrition_Flag'].value_counts(normalize=True).unstack() * 100
age_churn = age_churn.sort_values('Attrited Customer', ascending=False)
print("\nChurn Rate by Age Group:")
for idx, row in age_churn.iterrows():
    print(f"  {idx}: {row['Attrited Customer']:.1f}% churn")

# INSIGHT 3: Behavioral Patterns
print("\n📊 INSIGHT #3: BEHAVIORAL CHURN INDICATORS")
print("-" * 50)

# Compare churners vs non-churners on key metrics
churners = df[df['Attrition_Flag'] == 'Attrited Customer']
existing = df[df['Attrition_Flag'] == 'Existing Customer']

metrics = ['Months_Inactive_12_mon', 'Contacts_Count_12_mon', 'Total_Trans_Ct', 'Total_Trans_Amt', 'Avg_Utilization_Ratio']

print("Key Behavioral Differences (Churners vs Existing Customers):")
for metric in metrics:
    churn_avg = churners[metric].mean()
    existing_avg = existing[metric].mean()
    diff_pct = ((churn_avg - existing_avg) / existing_avg) * 100
    print(f"  {metric}:")
    print(f"    Churners: {churn_avg:.1f}")
    print(f"    Existing: {existing_avg:.1f}")
    print(f"    Difference: {diff_pct:+.1f}%")

# Additional key findings
print("\n🎯 KEY FINDINGS:")
print("-" * 50)
print(f"• Highest churn in income group: {income_churn.index[0]} ({income_churn.iloc[0]['Attrited Customer']:.1f}%)")
print(f"• Highest churn age group: {age_churn.index[0]} ({age_churn.iloc[0]['Attrited Customer']:.1f}%)")
print(f"• Churners have {((churners['Months_Inactive_12_mon'].mean() - existing['Months_Inactive_12_mon'].mean()) / existing['Months_Inactive_12_mon'].mean() * 100):.0f}% more inactive months")
print(f"• Churners make {((churners['Contacts_Count_12_mon'].mean() - existing['Contacts_Count_12_mon'].mean()) / existing['Contacts_Count_12_mon'].mean() * 100):.0f}% more contacts with bank")

print("\n" + "="*70)

