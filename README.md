# 🛒 Sample Superstore Data Analysis

## 📌 Project Overview

This project analyzes the **Sample Superstore** dataset using **Python**, **Pandas**, and **Matplotlib**.

The objective is to explore the dataset, clean the data, perform sales analysis, create pivot tables, and visualize key business insights.

---

## 🛠️ Technologies Used

- Python 3
- Pandas
- Matplotlib

---

## 📂 Dataset

**Dataset:** Sample Superstore

Main columns used:

- Order Date
- Ship Date
- Sales
- Profit
- Quantity
- Category
- Sub-Category
- Product Name
- Customer Name
- City
- State
- Region

---

## 📊 Project Steps

### 1. Data Exploration

- Display first and last rows
- Check dataset shape
- Check data types
- Generate descriptive statistics
- Detect missing values
- Detect duplicate rows

---

### 2. Data Cleaning

- Remove duplicate records
- Convert date columns to datetime format
- Create a new column (**Profit Rate**)

---

### 3. Sales Analysis

The project calculates:

- Total Sales
- Total Profit
- Total Quantity Sold
- Best Performing City
- Best Performing State
- Best Performing Region
- Best Selling Category
- Most Profitable Sub-Category
- Top 10 Customers
- Top 10 Products
- Top 10 Cities

---

### 4. Pivot Table Analysis

Created pivot tables for:

- Sales by Region
- Sales and Profit by Category
- Sales by State and Category
- Average Sales by Segment

---

### 5. Data Visualization

The project includes:

- 📊 Sales by Category
- 📊 Profit by Region
- 📊 Top 10 Products by Quantity
- 📈 Sales Over Time
- 🥧 Sales Distribution by Segment
- 📉 Sales Histogram
- 🔵 Sales vs Profit (Scatter Plot)

---

## 📈 Key Findings

- Technology generated the highest sales.
- The West region achieved the highest revenue.
- A small number of products generated most of the sales.
- Sales are concentrated among a limited number of customers.

---

## 💡 Recommendations

- Increase investment in Technology products.
- Improve marketing in low-performing regions.
- Maintain sufficient inventory for best-selling products.
- Focus customer retention strategies on high-value customers.

---

## 📁 Project Structure

```
Sample-Superstore-Analysis/
│
├── data/
│   └── Sample_Superstore.csv
│
├── images/
│   ├── sales_by_category.png
│   ├── profit_by_region.png
│   ├── top_products.png
│   ├── sales_over_time.png
│   ├── sales_by_segment.png
│   ├── sales_histogram.png
│   └── sales_vs_profit.png
│
├── analysis.py
├── report.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/hamzaboukaid/Sample-Superstore-Analysis.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis:

```bash
python analysis.py
```

Run the executive report:

```bash
python report.py
```

---

## 👨‍💻 Author

**Hamza Boukaid**

GitHub: https://github.com/hamzaboukaid