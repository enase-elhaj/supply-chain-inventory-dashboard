# Supply Chain Inventory Decision Dashboard

## Project Overview

This project presents an interactive Supply Chain Inventory Decision Dashboard built using Dash and Plotly. The application helps inventory planners and supply chain analysts monitor demand patterns, evaluate inventory levels, calculate safety stock requirements, and identify reorder points for products across multiple stores and categories.

The dashboard transforms historical sales and inventory data into actionable inventory management insights through interactive visualizations and decision-support metrics.


## Dataset

### Retail Store Inventory Forecasting Dataset

This project uses the **Retail Store Inventory Forecasting Dataset**, downloaded from **Kaggle**. The dataset contains over **73,000 daily records** of retail inventory and sales activity across multiple stores and products.

It includes operational, pricing, and external factors that influence demand, making it suitable for inventory analysis, demand forecasting, and supply chain optimization.

Key variables include:

* Date
* Store ID
* Product ID / SKU
* Category
* Region
* Inventory Level
* Units Sold
* Units Ordered
* Demand Forecast
* Price and Discounts
* Weather Conditions
* Holiday and Promotion Indicators
* Competitor Pricing
* Seasonality

The dataset is synthetic but designed to resemble real-world retail operations, providing a practical environment for exploring inventory management, forecasting techniques, and data-driven decision-making.

## Project Goal

The primary objective of this project is to support inventory planning decisions through demand analysis and inventory optimization metrics.

Specifically, the dashboard enables users to:

* Monitor historical demand trends
* Measure demand variability
* Estimate safety stock requirements
* Calculate reorder points
* Evaluate inventory health
* Generate inventory replenishment recommendations

The application is designed to simulate a real-world decision-support tool that could be used by inventory planners, supply chain analysts, procurement teams, and operations managers.

## Exploratory Data Analysis (EDA)

The exploratory analysis focused on understanding demand behavior, inventory patterns, and product performance.

Key analyses included:

### Data Inspection

* Dataset structure review
* Data type validation
* Missing value assessment
* Summary statistics generation

### Demand Analysis

* Daily demand trends
* Demand distribution across categories
* Product-level sales analysis
* Store-level demand comparisons

### Inventory Analysis

* Inventory level distributions
* Inventory variation across categories
* Inventory versus sales relationships

### Forecast Analysis

* Comparison of demand forecasts versus actual sales
* Forecast accuracy assessment

### Business Context Analysis

* Seasonal demand patterns
* Regional differences
* Pricing and discount effects on sales

## Data Preprocessing

Several preprocessing steps were performed to prepare the dataset for dashboard development.

### Feature Engineering

Created additional features including:

* Year
* Month
* Day Name

### Demand Metrics

Calculated product-level inventory metrics:

* Average Daily Demand
* Demand Standard Deviation
* Average Inventory Level
* Total Units Sold
* Average Forecast
* Average Product Price

### Lead Time Assumptions

Because supplier lead times were not available in the dataset, default lead times were assigned based on product category:

| Category    | Lead Time (Days) |
| ----------- | ---------------- |
| Groceries   | 3                |
| Toys        | 7                |
| Clothing    | 10               |
| Electronics | 14               |
| Furniture   | 21               |

Users may override these values dynamically within the dashboard.

### Safety Stock Calculation

Safety stock is calculated using:

SS = Z × σD × √LT

Where:

* SS = Safety Stock
* Z = Service Level Factor
* σD = Demand Standard Deviation
* LT = Lead Time

### Reorder Point Calculation

ROP = Average Daily Demand × Lead Time + Safety Stock

Where:

* ROP = Reorder Point

---

## Dashboard Features

The dashboard includes multiple interactive components that allow users to explore inventory performance and inventory planning metrics.

### User Controls

* Store Selection Dropdown
* Category Selection Dropdown
* Product Selection Dropdown
* Service Level Radio Buttons
* Lead Time Slider

### Key Performance Indicators (KPIs)

The dashboard dynamically displays:

* Average Daily Demand
* Demand Variability
* Recommended Safety Stock
* Reorder Point
* Average Inventory Level
* Inventory Recommendation Status

---

## Visualizations

### 1. Demand Trend Analysis

Interactive line chart showing historical demand trends over time.

### 2. Inventory Position Analysis

Bar chart comparing:

* Current Inventory
* Safety Stock
* Reorder Point

### 3. Service Level Sensitivity Analysis

Interactive comparison of safety stock requirements under:

* 90% Service Level
* 95% Service Level
* 99% Service Level


### 4. Monthly Category Demand Analysis

Animated bar chart showing monthly demand across product categories for the selected store. The animation highlights seasonality, changing demand patterns, and category-level trends over time, helping planners better understand demand dynamics and inventory requirements.

---

## Inventory Decision Engine

The dashboard provides automated inventory recommendations.

Decision logic:

* If Inventory ≤ Reorder Point → Reorder Now
* If Inventory > Reorder Point → Healthy Stock

This feature demonstrates how analytical results can be translated into business actions.

---

## Technologies Used

* Python
* Pandas
* NumPy
* Plotly
* Dash
* Matplotlib
* Seaborn
* Jupyter Notebook

---

## Project Structure

```text
Project2/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── retail_store_inventory.csv
│   ├── processed_inventory_data.csv
│   └── product_inventory_metrics.csv
│
└── notebooks/
    └── 01_eda_inventory.ipynb
```

## Running the Application

Clone the repository:

```bash
git clone git@github.com:enase-elhaj/supply-chain-inventory-dashboard.git
cd supply-chain-inventory-dashboard


git clone https://github.com/enase-elhaj/supply-chain-inventory-dashboard.git
cd supply-chain-inventory-dashboard
```

Create and activate a virtual environment:

```bash
python -m venv supply_chain
source supply_chain/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
python3 app.py
```

Open the application in your browser:

```text
http://127.0.0.1:8050
```
---

## Future Improvements

Potential future enhancements include:

* Machine learning demand forecasting
* Supplier performance analysis
* Lead time variability modeling
* Multi-echelon inventory optimization
* Inventory cost analysis
* Stockout risk prediction
* Cloud deployment using Render, Azure, or AWS

---

## Author

Enas Elhaj

M.S. Applied Artificial Intelligence & Data Science
University of Denver
