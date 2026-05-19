import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Sample Marketing Funnel Data
# -----------------------------
data = {
    "Channel": [
        "Facebook Ads",
        "Instagram Ads",
        "Google Ads",
        "LinkedIn Ads",
        "Email Marketing"
    ],
    "Visitors": [12000, 10000, 15000, 7000, 5000],
    "Leads": [2400, 2000, 3200, 1400, 1800],
    "Qualified_Leads": [900, 750, 1400, 600, 1000],
    "Customers": [300, 250, 500, 180, 450],
    "Spend": [50000, 40000, 70000, 35000, 15000],
    "Revenue": [150000, 120000, 300000, 100000, 250000]
}

# Create DataFrame
df = pd.DataFrame(data)

# -----------------------------
# KPI Calculations
# -----------------------------
df['Lead_Conversion_Rate'] = (df['Leads'] / df['Visitors']) * 100

df['Customer_Conversion_Rate'] = (df['Customers'] / df['Leads']) * 100

df['ROI'] = ((df['Revenue'] - df['Spend']) / df['Spend']) * 100

print("\n=== Marketing Funnel Dataset ===")
print(df)

# -----------------------------
# Funnel Analysis
# -----------------------------
funnel = {
    'Visitors': df['Visitors'].sum(),
    'Leads': df['Leads'].sum(),
    'Qualified Leads': df['Qualified_Leads'].sum(),
    'Customers': df['Customers'].sum()
}

funnel_df = pd.DataFrame(
    list(funnel.items()),
    columns=['Stage', 'Count']
)

print("\n=== Funnel Summary ===")
print(funnel_df)

# -----------------------------
# Visualization Settings
# -----------------------------
sns.set(style="whitegrid")

# -----------------------------
# 1. Funnel Visualization
# -----------------------------
plt.figure(figsize=(8, 5))
plt.bar(funnel_df['Stage'], funnel_df['Count'])

plt.title("Marketing Funnel Analysis")
plt.xlabel("Funnel Stage")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("funnel_visualization.png")
plt.show()

# -----------------------------
# 2. Channel-wise ROI
# -----------------------------
plt.figure(figsize=(10, 5))

sns.barplot(
    x='Channel',
    y='ROI',
    data=df
)

plt.title("Channel-wise ROI")
plt.xlabel("Marketing Channel")
plt.ylabel("ROI (%)")
plt.xticks(rotation=20)

plt.tight_layout()
plt.savefig("channel_roi.png")
plt.show()

# -----------------------------
# 3. Revenue vs Spend
# -----------------------------
revenue_spend = df[['Channel', 'Revenue', 'Spend']]

revenue_spend.plot(
    x='Channel',
    kind='bar',
    figsize=(10, 5)
)

plt.title("Revenue vs Spend")
plt.ylabel("Amount")

plt.tight_layout()
plt.savefig("revenue_vs_spend.png")
plt.show()

# -----------------------------
# 4. Conversion Rate by Channel
# -----------------------------
plt.figure(figsize=(10, 5))

sns.lineplot(
    x='Channel',
    y='Customer_Conversion_Rate',
    data=df,
    marker='o'
)

plt.title("Customer Conversion Rate by Channel")
plt.xlabel("Marketing Channel")
plt.ylabel("Conversion Rate (%)")

plt.tight_layout()
plt.savefig("conversion_rate.png")
plt.show()

# -----------------------------
# Export Dataset
# -----------------------------
df.to_csv("marketing_funnel_data.csv", index=False)

print("\nProject completed successfully!")
print("Charts saved as PNG files.")
print("Dataset exported as marketing_funnel_data.csv")
