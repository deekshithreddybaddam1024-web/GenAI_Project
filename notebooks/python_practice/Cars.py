import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set style for professional charts
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (15, 12)

# Load and clean data
df = pd.read_csv("../data/raw/cars.csv")
df["Mileage"] = pd.to_numeric(df["Mileage"], errors="coerce")
df = df.fillna(df.mean(numeric_only=True))

# Create 3x3 grid of charts
fig, axes = plt.subplots(3, 3, figsize=(18, 14))
fig.suptitle('CARS DATASET - GRAPHICAL INSIGHTS', fontsize=16, fontweight='bold')

# 1. Top 10 Brands by Average Price
brand_price = df.groupby("Brand")["Price"].mean().sort_values(ascending=False).head(10)
brand_price.plot(kind='barh', color='steelblue', ax=axes[0,0])
axes[0,0].set_title('Top 10 Brands by Avg Price', fontweight='bold')
axes[0,0].set_xlabel('Price (₹)')

# 2. Fuel Type Comparison
fuel_price = df.groupby("Fuel_Type")["Price"].mean()
fuel_price.plot(kind='bar', color=['#FF6B6B', '#4ECDC4'], ax=axes[0,1])
axes[0,1].set_title('Average Price by Fuel Type', fontweight='bold')
axes[0,1].set_ylabel('Price (₹)')

# 3. Transmission Type Effect
trans_price = df.groupby("Transmission")["Price"].mean()
trans_price.plot(kind='bar', color=['#95E1D3', '#F38181'], ax=axes[0,2])
axes[0,2].set_title('Average Price by Transmission', fontweight='bold')
axes[0,2].set_ylabel('Price (₹)')

# 4. Price Depreciation by Age
df["Car_Age"] = 2024 - df["Year"]
age_price = df.groupby("Car_Age")["Price"].mean().sort_index()
age_price.plot(kind='line', marker='o', color='#FF6B9D', linewidth=2, ax=axes[1,0])
axes[1,0].set_title('Price Depreciation by Car Age', fontweight='bold')
axes[1,0].set_xlabel('Car Age (Years)')
axes[1,0].set_ylabel('Average Price (₹)')
axes[1,0].grid(True, alpha=0.3)

# 5. Mileage Distribution
df['Mileage'].hist(bins=15, color='#1DD1A1', edgecolor='black', ax=axes[1,1])
axes[1,1].set_title('Mileage Distribution', fontweight='bold')
axes[1,1].set_xlabel('Mileage (km/l)')
axes[1,1].set_ylabel('Number of Cars')

# 6. Price Distribution
df['Price'].hist(bins=15, color='#0984E3', edgecolor='black', ax=axes[1,2])
axes[1,2].set_title('Price Distribution', fontweight='bold')
axes[1,2].set_xlabel('Price (₹)')
axes[1,2].set_ylabel('Number of Cars')

# 7. Owner Type Analysis
owner_price = df.groupby("Owner_Type")["Price"].mean()
colors = ['#FFB347', '#87CEEB', '#DDA0DD']
owner_price.plot(kind='bar', color=colors, ax=axes[2,0])
axes[2,0].set_title('Average Price by Owner Type', fontweight='bold')
axes[2,0].set_ylabel('Price (₹)')

# 8. Power vs Price Correlation
axes[2,1].scatter(df["Power"], df["Price"], alpha=0.6, color='#E74C3C', s=50)
axes[2,1].set_title('Engine Power vs Price Correlation', fontweight='bold')
axes[2,1].set_xlabel('Power (bhp)')
axes[2,1].set_ylabel('Price (₹)')
axes[2,1].grid(True, alpha=0.3)

# 9. Top Brands by Count
brand_count = df["Brand"].value_counts().head(8)
brand_count.plot(kind='barh', color='#C0FFEE', ax=axes[2,2])
axes[2,2].set_title('Top 8 Brands by Count', fontweight='bold')
axes[2,2].set_xlabel('Number of Cars')

plt.tight_layout()
plt.savefig('../reports/figures/cars_insights.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✓ Charts saved to: ../reports/figures/cars_insights.png")

# Print key numerical insights
print("\n" + "="*60)
print("KEY INSIGHTS SUMMARY")
print("="*60)

print(f"📊 Most Expensive Brand: {brand_price.index[0]} (₹{brand_price.iloc[0]:,.0f})")
print(f"💰 Most Affordable Brand: {brand_price.index[-1]} (₹{brand_price.iloc[-1]:,.0f})")

avg_petrol = df[df["Fuel_Type"]=="Petrol"]["Price"].mean()
avg_diesel = df[df["Fuel_Type"]=="Diesel"]["Price"].mean()
price_diff = ((avg_diesel - avg_petrol) / avg_petrol) * 100
print(f"⛽ Diesel costs {price_diff:.0f}% more than Petrol on average")

manual_avg = df[df["Transmission"]=="Manual"]["Price"].mean()
auto_avg = df[df["Transmission"]=="Automatic"]["Price"].mean()
trans_diff = ((auto_avg - manual_avg) / manual_avg) * 100
print(f"🔄 Automatic transmission costs {trans_diff:.0f}% more than Manual")

print(f"📈 Average Mileage: {df['Mileage'].mean():.1f} km/l")
print(f"🕐 Average Car Age: {df['Car_Age'].mean():.1f} years")
print(f"💵 Price Range: ₹{df['Price'].min():,.0f} - ₹{df['Price'].max():,.0f}")
print(f"🚗 Total Cars Analyzed: {len(df)}")

print("\n" + "="*60)
print("Opening interactive charts...")
print("="*60)

plt.show()
