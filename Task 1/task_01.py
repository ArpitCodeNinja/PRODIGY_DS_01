import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the data
df = pd.read_csv('Metadata_Country_API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv')
# Filter out regional aggregates and keep only individual countries
# Regional aggregates have empty 'Region' or 'IncomeGroup' values
country_df = df.dropna(subset=['Region', 'IncomeGroup'])
# Count the number of countries in each income group
income_counts = country_df['IncomeGroup'].value_counts()
# Create the bar chart
plt.figure(figsize=(12, 8))
bars = plt.bar(income_counts.index, income_counts.values, 
               color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#F9A602', '#6A0572'])
# Add labels and title
plt.xlabel('Income Group', fontsize=12, fontweight='bold')
plt.ylabel('Number of Countries', fontsize=12, fontweight='bold')
plt.title('Distribution of Countries by Income Group', fontsize=14, fontweight='bold')
# Add value labels on top of each bar
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + 0.5,
             f'{int(height)}', ha='center', va='bottom', fontweight='bold')
# Rotate x-axis labels for better readability
plt.xticks(rotation=45, ha='right')
# Adjust layout and display
plt.tight_layout()
plt.grid(axis='y', alpha=0.3)
plt.show()
# Print summary statistics
print("Summary Statistics:")
print(f"Total individual countries: {len(country_df)}")
print("\nCount by Income Group:")
for income_group, count in income_counts.items():
    print(f"{income_group}: {count} countries")
