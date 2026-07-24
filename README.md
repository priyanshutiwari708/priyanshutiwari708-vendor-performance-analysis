#  Vendor Performance & Product Analysis

##  Project Overview

This is an end-to-end data analytics project focused on analyzing vendor performance, product profitability, purchasing patterns, inventory efficiency, and sales performance.

The project transforms raw transactional data into actionable business insights using **Python, SQL/SQLite, statistical analysis, and Power BI**.

The complete workflow covers:

**Raw Data → Data Ingestion → Database → Data Cleaning & EDA → Statistical Analysis → Business Insights → Power BI Dashboard → Executive Report**

The objective is to help decision-makers identify high-performing vendors and products, optimize inventory, understand purchasing efficiency, reduce unsold capital, and uncover opportunities for improving profitability.

---

##  Business Objectives

The analysis was designed to answer key business questions:

- Which vendors contribute the most to sales and purchases?
- Which products generate the highest revenue?
- Which vendors have low inventory turnover?
- Which products have low sales but high profit margins?
- How much capital is tied up in unsold inventory?
- Does bulk purchasing reduce unit purchase cost?
- Is there a statistically significant difference in profitability between top-performing and low-performing vendors?
- Where can pricing, inventory, and vendor strategies be improved?

---

##  Power BI Dashboard

![Vendor Performance Dashboard](images/dashboard_overview.png)

The interactive Power BI dashboard provides an executive-level overview of vendor and product performance.

### Key KPIs

| KPI | Value |
|---|---:|
| Total Sales | $441.41M |
| Total Purchases | $307.34M |
| Gross Profit | $134.07M |
| Profit Margin | 30.37% |
| Unsold Capital | $2.71M |

### Dashboard Analysis

The dashboard includes:

- Top vendors by sales
- Top products by revenue
- Vendor purchase contribution
- Low-performing vendor identification
- Inventory turnover analysis
- Low-sales, high-margin product opportunities
- Sales vs. profitability analysis
- Key financial and operational KPIs

---

##  Exploratory Data Analysis

Exploratory Data Analysis was performed using Python to understand distributions, anomalies, relationships, and business patterns in the data.

Key areas analyzed include:

- Summary statistics
- Missing and zero-value analysis
- Negative profit and margin anomalies
- Outlier detection
- Purchase and sales relationships
- Inventory turnover
- Vendor and product performance
- Correlation analysis

The analysis identified cases of:

- Products purchased but never sold
- Negative gross profit transactions
- Extreme pricing and freight-cost outliers
- Slow-moving inventory
- High-margin products with low sales volumes

---

##  Key Business Insights

### 1. Strong Overall Profitability

The business generated approximately **$441.41M in sales** and **$134.07M in gross profit**, resulting in an overall profit margin of approximately **30.37%**.

However, approximately **$2.71M remains tied up in unsold inventory**, indicating an opportunity for improved inventory management.

### 2. Vendor Concentration

A significant proportion of purchasing is concentrated among a relatively small number of vendors.

The **top 10 vendors account for approximately 65.69% of total purchases**, which may create supplier concentration and supply-chain dependency risks.

### 3. Low-Sales, High-Margin Opportunities

The analysis identified **198 brands with relatively low sales but high profit margins**.

These products represent potential opportunities for:

- Targeted promotions
- Pricing optimization
- Improved product visibility
- Marketing campaigns

### 4. Bulk Purchasing Efficiency

Analysis of purchasing patterns showed that larger purchase quantities were associated with significantly lower average unit costs.

This suggests that strategic bulk purchasing may provide procurement cost advantages when balanced with inventory demand.

### 5. Inventory Optimization

Low inventory turnover among certain vendors contributes to capital being locked in unsold stock.

Improved demand forecasting, purchasing controls, and targeted clearance strategies could help reduce inventory exposure.

### 6. Statistical Analysis of Vendor Profitability

A statistical comparison was performed between top-performing and low-performing vendor groups.

The analysis found a meaningful difference in their average profit margins:

- Top Vendors: approximately **31.17%**
- Low-Performing Vendors: approximately **41.55%**

The hypothesis test rejected the null hypothesis, indicating a statistically significant difference between the profitability patterns of the two vendor groups.

This suggests that some lower-volume vendors maintain higher margins but struggle with sales volume, creating opportunities for pricing and marketing optimization.

---

##  Business Recommendations

Based on the analysis:

1. **Optimize pricing strategies** for low-sales, high-margin products to increase sales volume while protecting profitability.
2. **Reduce excessive vendor concentration** to lower supply-chain dependency risk.
3. **Use bulk purchasing strategically** where demand supports larger inventory commitments.
4. **Reduce slow-moving inventory** through improved purchasing decisions and targeted clearance strategies.
5. **Support high-margin, low-volume vendors/products** through targeted marketing and distribution improvements.
6. **Monitor inventory turnover continuously** to prevent excessive capital from becoming tied up in unsold stock.

---

##  Tools & Technologies

- **Python** — Data processing, analysis, and automation
- **Pandas** — Data manipulation and aggregation
- **NumPy** — Numerical analysis
- **Matplotlib / Seaborn** — Exploratory data visualization
- **SciPy / Statistics** — Hypothesis testing and statistical analysis
- **SQLite / SQL** — Data storage and querying
- **Jupyter Notebook** — Exploratory and analytical workflow
- **Power BI** — Data modeling, DAX measures, KPI development, and dashboard visualization
- **Git & GitHub** — Version control and project documentation

---

## 🔄 Project Workflow

```text
Raw Transactional Data
        ↓
Python Data Ingestion
        ↓
SQLite Database
        ↓
Data Cleaning & Transformation
        ↓
Exploratory Data Analysis
        ↓
Vendor & Product Analysis
        ↓
Statistical Analysis
        ↓
Processed Analytical Dataset
        ↓
Power BI Data Model + DAX
        ↓
Interactive Dashboard
        ↓
Executive Analysis Report
```

---

##  Repository Structure

```text
vendor-performance-analysis/
│
├── data1/
│   └── vendor_sales_summary.csv
│
├── notebook/
│   ├── eda.ipynb
│   └── vendor performance analysis.ipynb
│
├── src/
│   ├── ingestion_db.py
│   └── get_vendor_summary.py
│
├── power bi/
│   └── vendor.pbix
│
├── images/
│   └── dashboard_overview.png
│
├── report/
│   └── Master_Vendor_Analysis_Report.pdf
│
├── .gitignore
└── README.md
```

> Large raw datasets and the local SQLite database are excluded from this repository due to file-size limitations. A processed analytical dataset is included for reference.

---

##  Detailed Analysis Report

A comprehensive analytical report is included in:

`report/Master_Vendor_Analysis_Report.pdf`

The report contains:

- Executive summary
- Exploratory data analysis
- Statistical summaries
- Correlation analysis
- Vendor concentration analysis
- Bulk purchasing analysis
- Inventory turnover analysis
- Hypothesis testing
- Strategic business recommendations

---

## Skills Demonstrated

This project demonstrates practical experience in:

- End-to-end data analytics workflow
- Data ingestion and transformation
- SQL and database integration
- Exploratory Data Analysis (EDA)
- Data cleaning and validation
- Statistical hypothesis testing
- Business KPI development
- DAX and Power BI data modeling
- Interactive dashboard development
- Business insight generation
- Data storytelling and executive reporting

---

##  Author

**Priyanshu Tiwari**
www.linkedin.com/in/priyanshu-tiwari-096172378

Data Analytics | Python | SQL | Power BI |Statistics
