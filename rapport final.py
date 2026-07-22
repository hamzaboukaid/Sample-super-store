import pandas as pd
import matplotlib.pyplot as plt
plt.style.use("ggplot")

df = pd.read_csv('Sample_ Superstore.csv')
print(df)
ca_total = df['Sales'].sum()
print(ca_total)
Profit_total = df['Profit'].sum()
print(Profit_total)
top5_p = df.groupby('Product ID')['Sales'].sum().sort_values(ascending=False).head(5)
top5_c = df.groupby('Customer ID')['Sales'].sum().sort_values(ascending=False).head(5)
print(top5_p)
print(top5_c)
print(df.groupby('Region')['Sales'].sum().idxmax())
print(df.groupby('Category')['Sales'].sum().idxmax())
df['Order Date'] = pd.to_datetime(df['Order Date'],format='mixed')
df['Month'] = df['Order Date'].dt.month_name()
print(df.groupby('Month')['Sales'].sum().idxmax())
#visualisation
sales_by_product = df.groupby('Product ID')['Sales'].sum().sort_values(ascending=False).head().plot(kind='bar')
plt.title('PRODUCT BY SALES' )
plt.xlabel('Product')
plt.ylabel('Sales')
plt.show()

sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False).head().plot(kind='bar')
plt.title('Region BY SALES' )
plt.xlabel('Region')
plt.ylabel('Sales')
plt.show()

sales_over_time = df.groupby('Order Date')['Sales'].sum().plot(kind='line')
plt.title('date by sales')
plt.xlabel('date')
plt.ylabel('sales')
plt.show()

# Conclusions :
# La catégorie Technology génère le plus de chiffre d'affaires.
# La région West réalise les meilleures ventes.
# Quelques produits réalisent une grande partie des ventes.
# Sales are concentrated in a limited number of customers.

# Recommandations :
# Investir davantage dans les produits Technology.
# Renforcer les campagnes marketing dans les régions moins performantes.
# Improve inventory management for top-selling products.