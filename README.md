# 🛍️ Myntra Product Catalog Analysis: End-to-End Data Pipeline

## 📌 Project Overview

This project focuses on analyzing the Myntra product catalog and developing an end-to-end data pipeline using Data Analytics, SQL, Machine Learning and Deep Learning.

The project uses a single Myntra product dataset of 1,500 clothing and footwear listings and gradually transforms it into business insights and a deployed price prediction model.

## 🎯 Project Objectives

- Clean and preprocess the product dataset.
- Perform Exploratory Data Analysis (EDA) to understand prices, discounts, categories, brands and ratings.
- Use SQL to answer business-related questions.
- Build, tune and evaluate Machine Learning models to predict product MRP.
- Deploy the final model as a live Streamlit web app.
- Explore Deep Learning approaches for MRP prediction.

## 🗂️ Project Roadmap

| Part | Project Stage | Status |
|---|---|---|
| Part 1 | Exploratory Data Analysis (EDA) | ✅ Completed |
| Part 2 | SQL Analysis | ✅ Completed |
| Part 3 | Machine Learning and Deployment | ✅ Completed |
| Part 4 | Deep Learning | 🔄 In Progress |

---

# 📊 Part 1: Exploratory Data Analysis (EDA)

## Problem Statement

Fashion e-commerce teams need to understand their product catalog: how products are priced, how discounts are used, how customers rate products and which brands and categories lead. This part cleans the raw product data and explores it to find useful patterns.

## Dataset Information

- Dataset: `Myntra Dataset.csv`
- Product records: 1,500
- Columns: 11
- Brands: 20
- Sub-categories: 24

### Dataset Columns

1. Product_ID
2. Product_Name
3. Brand
4. Gender
5. Category
6. Sub_Category
7. MRP
8. Selling_Price
9. Discount_Pct
10. Rating
11. Rating_Count

## Data Cleaning and Preprocessing

The following steps were performed:

- Filled 3 missing Sub_Category values with the most common value.
- Filled 3 missing Selling_Price values with the median.
- Removed invalid ratings (such as -1 and 5.5) and filled missing ratings using the median rating of the same brand.
- Removed invalid rating counts (such as -500 and 999999) and filled missing values with the median.
- Standardized mixed-case Category names (for example "clothing" and "FOOTWEAR").
- Removed extra spaces from product names.
- Handled outliers in MRP, Selling_Price and Rating_Count using the IQR method (capping).
- Kept one genuine 90% discount (Adidas Men Running Shoes) because it is a real promotion.

After cleaning, no missing values were left in any column.

## Exploratory Data Analysis

The analysis included:

- Univariate analysis of category, sub-category, gender and brand.
- Distribution analysis of MRP, selling price, discount percentage, rating and rating count.
- Bivariate analysis of MRP vs selling price and rating vs rating count.
- Brand analysis based on average rating.

## Key Findings

- Category mix: Clothing has 1,056 products (about 70%) and Footwear has 444 (about 30%).
- Sub-categories: Sports Shoes is the largest (293 products) and Sports Bras the smallest (2 products).
- Brands: Puma (121), Biba (120) and Adidas (120) lead, and no single brand dominates.
- Gender: Women's products are slightly more than Men's products.
- Pricing: Most MRPs are between ₹2,000 and ₹3,000, and most products sell between ₹1,000 and ₹3,000.
- Discounts: Most discounts are 30–40%, with 40% the most common. Discounts above 50% are rare.
- Price relationship: MRP and selling price are almost perfectly related (correlation 0.984).
- Ratings: Most ratings are between 4.1 and 4.6.
- Top rated brands: ASICS (4.67), New Balance (4.59), Manyavar (4.57), Skechers (4.46) and Fabindia (4.45).
- Rating counts: A few bestsellers receive most of the ratings, while most products get far fewer.

## Business Insights

- The catalog is mostly clothing, with Sports Shoes as the main footwear line.
- A similar discount pattern is used across the whole catalog.
- Customers are mostly happy, since ratings are high across brands and categories.
- The clean dataset is ready for SQL analysis and predictive modeling.

---

# 🗄️ Part 2: SQL Analysis

## Problem Statement

Business teams often answer questions about products and customers using SQL. This part analyzes the Myntra Product Catalog dataset in MySQL to understand brand performance, pricing patterns, discount strategies, product categories and customer ratings.

## Objectives

- Analyze product listings using SQL queries.
- Identify unique brands and compare product counts across categories.
- Explore product prices and classify products into Budget, Mid-range and Premium segments.
- Examine the relationship between discounts and customer ratings.
- Rank brands based on total customer ratings using window functions.
- Use stored procedures to retrieve a brand's most-rated products.
- Apply subqueries to compare product prices and brand ratings.
- Derive meaningful business insights from query results.

## SQL Skills Practised

`SELECT`, `WHERE`, `DISTINCT`, `ORDER BY`, `LIMIT`, aggregate functions, `GROUP BY`, `HAVING`, `CASE WHEN`, window functions, stored procedures and subqueries.

## Key Findings

- The dataset contains 1,500 products across 20 brands and 24 sub-categories.
- Mid-range products form the largest price segment, with 774 products.
- Footwear has a higher average price than clothing.
- Nike leads in total customer ratings among the analyzed brands.
- Products with discounts of 40% or more have a lower average rating than the remaining products.
- Only three brands have an average rating above 4.5.

## Business Insights

- Mid-range pricing is the core of the catalog.
- Heavier discounts do not lead to higher customer ratings.
- Total ratings and average ratings tell different stories about a brand, so both should be checked.

---

# 🤖 Part 3: Machine Learning and Deployment

## Problem Statement

Every new product needs an MRP. In this stage, Machine Learning regression algorithms are used to predict a product's MRP from its brand, gender, category, sub-category and customer rating details, using only information known before a price is set.

## Dataset Information

- Dataset: Cleaned dataset prepared in Part 1
- Original records: 1,500
- Repeated rows removed: 845
- Unique records used for modelling: 655
- Input features: 6 (46 columns after One-Hot Encoding)
- Target variable: `MRP`

### Input Features

- Brand
- Gender
- Category
- Sub_Category
- Rating
- Rating_Count

### Columns Not Used

- Product_ID and Product_Name (identifiers only)
- Selling_Price and Discount_Pct (would leak the answer)

## Machine Learning Workflow

The following steps were implemented:

1. Loaded the cleaned dataset from Part 1.
2. Fixed 3 wrongly labelled clothing rows.
3. Dropped identifier and leaky columns.
4. Removed 845 repeated rows before splitting.
5. Encoded categorical variables using One-Hot Encoding.
6. Split the dataset into training and testing sets (80:20, 524 and 131 rows).
7. Applied StandardScaler (fitted on training data only).
8. Built and compared eight regression models.
9. Tuned the models using GridSearchCV.
10. Evaluated the models using R² and MAE and checked for overfitting.
11. Compared actual and predicted MRP values.
12. Saved the final model and deployed it as a Streamlit app.

## Regression Algorithms Implemented

| Algorithm | Description |
|---|---|
| Linear Regression | Fits a straight-line formula through all features. |
| Decision Tree | Splits products using yes / no questions. |
| Random Forest | Averages the predictions of many decision trees. |
| Gradient Boosting | Builds trees that fix the errors of the previous trees. |
| AdaBoost | Boosting method that gives more weight to hard examples. |
| XGBoost | Fast and regularized gradient boosting. |
| Support Vector Regression (SVR) | Fits a smooth curve within a margin of error. |
| K-Nearest Neighbors (KNN) | Averages the prices of the 5 most similar products. |

## Hyperparameter Tuning

Used GridSearchCV to optimize the models. The biggest change was for SVR.

| Model | R² Before Tuning | R² After Tuning |
|---|---:|---:|
| SVR | -0.029 | 0.958 |
| Linear Regression | 0.951 | 0.951 |
| Gradient Boosting | 0.942 | 0.949 |
| XGBoost | 0.935 | 0.941 |
| Random Forest | 0.941 | 0.941 |
| KNN | 0.891 | 0.940 |
| Decision Tree | 0.920 | 0.920 |
| AdaBoost | 0.809 | 0.894 |

**Best SVR hyperparameters:** C = 10,000, gamma = 0.01, kernel = RBF.

## Final Model Evaluation

### Final Model Selection

Tuned Support Vector Regression (SVR) was selected because it has the highest test R², the lowest average error and a small gap between training and test scores (0.013).

### Final Model Performance

- Model: Support Vector Regression (RBF kernel)
- Test R²: 0.958
- Test MAE: ₹309
- Average Percentage Error: 8.09%

## Model Saving and Deployment

The final model and supporting objects were saved with Joblib:

- `myntra_model.pkl` – The tuned SVR model.
- `myntra_scaler.pkl` – The fitted StandardScaler.
- `myntra_columns.pkl` – The 46 feature names in training order.
- `myntra_options.pkl` – Dropdown options and rating limits for the app.

## 🚀 Live Streamlit Application

The trained model has been deployed using Streamlit, allowing users to predict a product's MRP.

**Try the live application here:**

🔗 [Myntra MRP Predictor – Live App](https://myntra-appuct-catalog-analysis-9momic57qdghlagw7vnsur.streamlit.app/)

### Application Features
- Select brand, gender, category and sub-category.
- Enter the rating and rating count.
- Get the estimated MRP in ₹ from the tuned SVR model.

## Key Business Insights

- Brand, category and ratings together predict MRP well (R² 0.958).
- Cleaning the data (removing repeated rows and leaky columns) matters more than choosing a complex algorithm.
- Default settings can hide a model's real potential, as tuning took SVR from the worst model to the best.
- Plain Linear Regression came very close to the best model without tuning.
- Only 655 unique products are behind the model, so predictions should be treated as approximate price estimates rather than guaranteed prices.

---

# 🧠 Part 4: Deep Learning

## Status

🔄 **In progress.** This stage will explore an Artificial Neural Network (ANN) for predicting MRP and compare it with the Machine Learning models from Part 3 on the same test data.

---

# 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | MySQL, MySQL Workbench |
| Machine Learning | Scikit-learn, XGBoost |
| Data Preprocessing | One-Hot Encoding, StandardScaler |
| Model Optimization | GridSearchCV |
| Model Evaluation | R² Score, MAE |
| Model Saving | Joblib |
| Web App and Deployment | Streamlit, Streamlit Community Cloud |
| Development Environment | Jupyter Notebook |
| Upcoming Technologies | Deep Learning (ANN) |

---

# 📁 Project Structure

```text
Myntra-Product-Catalog-Analysis/
│
├── README.md
│
├── Data/
│
├── EDA-Part-1/
│
├── SQL-Part-2/
│   ├── Myntra_SQL_Project.sql
│   └── Myntra_SQL_Project.pptx
│
└── ML-Part-3/
    ├── README.md
    ├── Myntra_MRP_Prediction_ML.ipynb
    ├── Myntra_MRP_ML_Presentation.pptx
    └── app/
        ├── app.py
        ├── requirements.txt
        ├── myntra_model.pkl
        ├── myntra_scaler.pkl
        ├── myntra_columns.pkl
        └── myntra_options.pkl
```

---

# 🚀 How to Run the Project

## Part 1: EDA

1. Clone or download this repository.
2. Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn jupyter
```

3. Open Jupyter Notebook:

```bash
jupyter notebook
```

4. Navigate to the `EDA-Part-1` folder.
5. Open the EDA notebook and run the notebook cells.

## Part 2: SQL

1. Install MySQL and MySQL Workbench.
2. Open `SQL-Part-2/Myntra_SQL_Project.sql` in MySQL Workbench.
3. Create the database and table, and import the cleaned dataset.
4. Run the queries one by one and compare the outputs.

## Part 3: Machine Learning

1. Install the required Python libraries:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost joblib jupyter
```

2. Navigate to the `ML-Part-3` folder.
3. Make sure the dataset file is available at the file path specified in the notebook.
4. Open `Myntra_MRP_Prediction_ML.ipynb` and run the notebook cells sequentially.
5. To run the web app locally:

```bash
cd ML-Part-3/app
pip install -r requirements.txt
streamlit run app.py
```

---

# 🔮 Future Enhancements

- Complete the Deep Learning stage and compare it with the Machine Learning models.
- Show an estimated price range along with the predicted MRP in the app.
- Add more product details (fabric, style, season) to improve predictions.
- Explore advanced feature engineering techniques.
- Combine all stages into a complete end-to-end analytical workflow.

---

# 👩‍💻 Author

**Krunali Pujari**

- GitHub: [Krunali23](https://github.com/Krunali23/)
- LinkedIn: [Krunali Pujari](https://www.linkedin.com/in/krunali-pujari-ab6355343/)

⭐ If you find this project useful, feel free to explore the repository as the remaining stage is added.
