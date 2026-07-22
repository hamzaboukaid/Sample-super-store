import pandas as pd
import matplotlib.pyplot as plt
plt.style.use("ggplot")

df = pd.read_csv('Sample_ Superstore.csv')
# ==========================================
# Data Exploration
# ==========================================
print(df.head(10))
print(df.tail(10))
print(df.shape)
print(df.dtypes)
print(df.describe())
print(df.isna().sum())
print(df.duplicated().sum())
print(df.columns)
print('....partie 1 fini ...')

# ==========================================
# Data Cleaning & Preprocessing
# ==========================================

df.drop_duplicates(inplace=True)
print(df.duplicated().sum())
print(df.isna().sum())
df['Order Date'] = pd.to_datetime(df['Order Date'],format='mixed') 
df['Ship Date'] = pd.to_datetime(df['Ship Date'],format='mixed')
df['Profit_Rate'] = df['Profit'] / df['Sales']
# print(df)
df.info()

# ==========================================
# Sales Analysis
# ==========================================

ca_total = df['Sales'].sum()
print(ca_total)
# print(df)
print(df['Profit'].sum())
print(df['Quantity'].sum())

top_v = df.groupby('City')['Sales'].sum()
print(top_v.idxmax())

# Best Performing State

top_s = df.groupby('State')['Sales'].sum()
print(top_s.idxmax())
print(df.groupby('Region')['Profit'].sum().idxmax())
print(df.groupby('Product ID')['Quantity'].sum().idxmax())

print(df.groupby('Customer ID')['Sales'].sum().idxmax())
print(df.groupby('Category')['Sales'].sum().idxmax())
print(df.groupby('Sub-Category')['Profit'].sum().idxmax())
print(df.groupby('Category')['Sales'].mean())
prd_cher = df.loc[df['Sales'].idxmax(),'Product ID']
prd_moinscher = df.loc[df['Sales'].idxmin(),'Product ID']
# Top 10 Customers by Sales
print('7'*77)
top_10 = df.groupby('Customer ID')['Sales'].sum().sort_values(ascending=False).head(10)
print(top_10)
top_P = df.groupby('Product ID')['Quantity'].sum().sort_values(ascending=False).head(10)
print(top_P)
top_V = df.groupby('City')['Sales'].sum().sort_values(ascending=False).head(10)
print(top_V)
# ==========================================
# Pivot Table Analysis
# ==========================================
T = df.pivot_table(
    index='Region',
    values='Sales',
    aggfunc='sum'
)
print(T)
D =df.pivot_table(
    index = 'Category',
    values = ['Sales', 'Profit'],
    aggfunc='sum'
)
print(D)
N = df.pivot_table(
    index = 'State',
    columns = 'Category',
    values = 'Sales'
)
print(N)
C=df.pivot_table(
    index = 'Segment',
    values = 'Sales',
    aggfunc= 'mean'
)
print(C)
# ==========================================
# Data Visualization
# ==========================================
sales_by_category = df.groupby('Category')['Sales'].sum()  # Sales by Category
sales_by_category.plot(kind='bar')
plt.title('Sales by Category')
plt.xlabel('Category')
plt.ylabel('Sales')
plt.show()

profit_by_region = df.groupby('Region')['Profit'].sum().plot(kind='bar')  # Profit by Region
plt.title('REGION by PROFIT')
plt.xlabel('Region')
plt.ylabel('Profit')
plt.show()

top_products = df.groupby('Product ID')['Quantity'].sum().sort_values(ascending=False).head(10).plot(kind='bar')  # Top 10 Products by Quantity
plt.title('top product by quantity')
plt.xlabel('product')
plt.ylabel('quantity')
plt.show()

sales_over_time = df.groupby('Order Date')['Sales'].sum().plot(kind='line')  # Sales Trend Over Time
plt.title('Sales Over Time')
plt.xlabel('date')
plt.ylabel('sales')
plt.show()

sales_by_segment = df.groupby('Segment')['Sales'].sum().plot(kind='pie',autopct='%1.1f%%')  # Sales Distribution by Segment
plt.ylabel('')
plt.show()

df['Sales'].plot(kind='hist',bins=5)  # Sales Histogram

plt.show()

df.plot(kind='scatter',x='Sales',y='Profit')  # Sales vs Profit
plt.show()

