# 🛍️ Myntra MRP Prediction – Machine Learning

## 📌 Project Overview
This project focuses on predicting the **MRP (Maximum Retail Price)** of Myntra products using Machine Learning regression algorithms.

The objective is to estimate a product's MRP from its brand, gender, category, sub-category and customer rating details, using only information that is known before a price is set.

This is **Part 3** of the **Myntra Product Catalog Analysis** project.

The cleaned dataset prepared in Part 1 (EDA) is used to train, evaluate, compare and optimize multiple Machine Learning regression models.

| Part | Topic | Tools |
|------|-------|-------|
| Part 1 | Exploratory Data Analysis | Python, Pandas, Matplotlib, Seaborn |
| Part 2 | SQL Analysis | MySQL |
| **Part 3** | **MRP Prediction (this project)** | **Python, scikit-learn, Streamlit** |

---

## 🌐 Live Demo
🔗 **Try the app:** [Myntra MRP Predictor](https://myntra-appuct-catalog-analysis-9momic57qdghlagw7vnsur.streamlit.app/)

Select the brand, gender, category and sub-category, enter the rating and rating count, and the app returns an estimated MRP using the tuned SVR model.

---

## 🎯 Project Objectives
* Prepare the cleaned dataset for Machine Learning.
* Fix wrong labels and remove columns that would leak the answer.
* Remove repeated rows before splitting the data.
* Encode categorical variables using One-Hot Encoding.
* Perform train-test splitting.
* Apply feature scaling using StandardScaler.
* Build and compare eight regression algorithms.
* Evaluate models using R² and MAE.
* Optimize models using GridSearchCV.
* Check the models for overfitting.
* Compare actual and predicted MRP values.
* Select the final model and deploy it as a Streamlit web app.

---

## 📂 Dataset Information
* **Dataset:** `Myntra_Main_Dataset.csv`
* **Original cleaned records:** 1,500
* **Columns:** 11
* **Repeated rows removed:** 845
* **Unique records used for modelling:** 655
* **Input features:** 6 (46 columns after One-Hot Encoding)
* **Target variable:** MRP (in ₹)

### Dataset Features
| Feature | Description | Type |
|---------|-------------|------|
| Brand | Brand of the product (20 brands) | Categorical |
| Gender | Men or Women | Categorical |
| Category | Clothing or Footwear | Categorical |
| Sub_Category | Product type (24 sub-categories) | Categorical |
| Rating | Average customer rating | Numerical |
| Rating_Count | Number of customer ratings | Numerical |
| MRP | Maximum Retail Price of the product | Target |

### Columns Not Used
| Column | Reason |
|--------|--------|
| Product_ID | Identifier only, no pricing information |
| Product_Name | Identifier only, no pricing information |
| Selling_Price | Built from MRP and discount, so it would leak the answer |
| Discount_Pct | Built together with the selling price, so it would leak the answer |

### Repeated Rows
After the identifier and price columns were removed, **845 of the 1,500 rows were exact copies of another row**.

If the same product appears in both the training and test sets, the model is graded on rows it has already seen and the score looks better than it really is. Repeated rows were therefore removed **before** the train-test split, leaving 655 unique products.

---

## ⚙️ Machine Learning Workflow
The complete Machine Learning pipeline consists of the following steps:

### Step 1: Load the Cleaned Dataset
* Loaded the cleaned dataset generated during Part 1.
* Checked dataset dimensions, data types and missing values.

### Step 2: Fix Labels and Remove Unnecessary Columns
* Corrected 3 clothing rows that were wrongly labelled as Sports Shoes (relabelled as Kurtis).
* Dropped Product_ID and Product_Name because they are only identifiers.
* Dropped Selling_Price and Discount_Pct to avoid data leakage.

### Step 3: Remove Repeated Rows
* Removed 845 repeated rows using `drop_duplicates()`.
* Kept 655 unique products.

### Step 4: Encode Categorical Variables
Used One-Hot Encoding (with the first level dropped) to convert categorical features into numerical columns.

* Brand
* Gender
* Category
* Sub_Category

The 6 input features became **46 columns** (2 numerical columns and 44 encoded columns).

### Step 5: Feature and Target Separation
* Independent variables (X): 46 input columns.
* Dependent variable (y): MRP.

### Step 6: Train-Test Split
Used `train_test_split()` to divide the dataset:

* Training data: 80% (524 rows)
* Testing data: 20% (131 rows)
* Random state: 42

### Step 7: Feature Scaling
Applied StandardScaler to standardize the input features.

* The scaler was fitted on the training data only.
* The same scaler was then applied to the test data.

---

## 🧠 Regression Algorithms Implemented
Eight Machine Learning regression algorithms were implemented and compared.

| Algorithm | Description |
|-----------|-------------|
| Linear Regression | Fits a straight-line formula through all features. |
| Decision Tree | Splits products using yes / no questions. |
| Random Forest | Averages the predictions of many decision trees. |
| Gradient Boosting | Builds trees that fix the errors of the previous trees. |
| AdaBoost | Boosting method that gives more weight to hard examples. |
| XGBoost | Fast and regularized gradient boosting. |
| Support Vector Regression (SVR) | Fits a smooth curve within a margin of error. |
| K-Nearest Neighbors (KNN) | Averages the prices of the 5 most similar products. |

All eight models were trained on the same scaled training data and evaluated on the unseen test data.

---

## 📊 Model Evaluation
The following evaluation metrics were used:

| Metric | Purpose |
|--------|---------|
| R² Score | Shows how much of the price variation the model explains (1.0 is perfect). |
| MAE (Mean Absolute Error) | Shows the average error in rupees (lower is better). |
| Train vs Test R² | Checks whether a model is overfitting. |
| Average Percentage Error | Shows the average error as a percentage of the actual MRP. |

### Results Before Tuning (default settings)
| Model | Test R² | MAE |
|-------|---------|-----|
| Linear Regression | 0.951 | ₹332 |
| Gradient Boosting | 0.942 | ₹353 |
| Random Forest | 0.941 | ₹346 |
| XGBoost | 0.935 | ₹377 |
| Decision Tree | 0.920 | ₹415 |
| KNN | 0.891 | ₹423 |
| AdaBoost | 0.809 | ₹769 |
| SVR | -0.029 | ₹1,642 |

Linear Regression was the strongest model before tuning. The default SVR scored below zero, which means it was worse than predicting the average MRP for every product.

---

## 🎯 Hyperparameter Tuning
Applied **GridSearchCV** to optimize the models, scored on R² with cross-validation.

| Model | R² Before Tuning | R² After Tuning |
|-------|------------------|-----------------|
| **SVR** | -0.029 | **0.958** |
| Linear Regression | 0.951 | 0.951 (nothing to tune) |
| Gradient Boosting | 0.942 | 0.949 |
| XGBoost | 0.935 | 0.941 |
| Random Forest | 0.941 | 0.941 |
| KNN | 0.891 | 0.940 |
| Decision Tree | 0.920 | 0.920 |
| AdaBoost | 0.809 | 0.894 |

### Tuned SVR
* Kernel: RBF
* **Best hyperparameters:** C = 10,000 and gamma = 0.01
* The default value C = 1 is too cautious for a target measured in thousands of rupees, so the default model stayed almost flat. A larger C let the model follow the real price pattern.

Tuning helped SVR, KNN and AdaBoost the most. Decision Tree, Random Forest and Linear Regression did not improve.

---

## 🏆 Final Model Evaluation

### Final Leaderboard (after tuning, on the test set)
| Rank | Model | Test R² | MAE |
|------|-------|---------|-----|
| 1 | **SVR** | **0.958** | **₹309** |
| 2 | Linear Regression | 0.951 | ₹332 |
| 3 | Gradient Boosting | 0.949 | ₹324 |
| 4 | XGBoost | 0.941 | ₹351 |
| 5 | Random Forest | 0.941 | ₹346 |
| 6 | KNN | 0.940 | ₹336 |
| 7 | Decision Tree | 0.920 | ₹378 |
| 8 | AdaBoost | 0.894 | ₹490 |

### Overfitting Check
The gap between training R² and test R² shows how much a model memorizes the training data (smaller is safer).

| Model | Train R² | Test R² | Gap |
|-------|----------|---------|-----|
| Linear Regression | 0.961 | 0.951 | 0.010 |
| **SVR** | 0.970 | 0.958 | 0.013 |
| Gradient Boosting | 0.986 | 0.949 | 0.037 |
| Random Forest | 0.980 | 0.941 | 0.039 |
| XGBoost | 0.987 | 0.941 | 0.046 |
| KNN | 0.999 | 0.940 | 0.059 |
| AdaBoost | 0.965 | 0.894 | 0.072 |
| Decision Tree | 0.994 | 0.920 | 0.074 |

Linear Regression and SVR have the smallest gaps, so they generalize best.

### Final Model Selection
**Selected Model: Tuned Support Vector Regression (SVR)**

SVR was selected because:
* It has the highest test R² (0.958).
* It has the lowest average error (₹309).
* Its train-test gap is small (0.013), so it is not memorizing the training data.

### Final Model Performance
| Metric | Result |
|--------|--------|
| Model | Support Vector Regression (RBF kernel) |
| Best Hyperparameters | C = 10,000, gamma = 0.01 |
| Test R² | 0.958 |
| Test MAE | ₹309 |
| Average Percentage Error | 8.09% |

---

## 🔍 Actual vs Predicted MRP
Predictions of the final model were compared with the actual MRP on the test set.

* The average percentage error across the test set is **8.09%**.
* Most predictions are close to the actual MRP, while a few show larger differences.
* The model both overestimates and underestimates prices.
* SVR learns pricing patterns from brand, gender, category, sub-category and ratings. It does not memorize exact MRP values.
* The larger errors show where the model can still be improved.

**Key Observation:** The SVR model captures the overall pricing pattern well, but individual predictions may differ from the actual MRP.

---

## 💾 Model Saving and Deployment Preparation
The final tuned SVR model and its supporting objects were saved using Joblib.

### Generated Files
| File | Description |
|------|-------------|
| `myntra_model.pkl` | The trained and tuned SVR model. |
| `myntra_scaler.pkl` | The StandardScaler fitted on the training data. |
| `myntra_columns.pkl` | The 46 feature names in the order used for training. |
| `myntra_options.pkl` | Dropdown options and rating limits for the app form. |

These files are loaded by the Streamlit app to predict the MRP of a product.

> The same scaler and column order used in training must be used for every new prediction.

---

## 🖥️ Streamlit App (Deployment)
The saved model is deployed as a web app using **Streamlit Community Cloud**.

🔗 **Live app:** [https://myntra-appuct-catalog-analysis-9momic57qdghlagw7vnsur.streamlit.app/](https://myntra-appuct-catalog-analysis-9momic57qdghlagw7vnsur.streamlit.app/)

### What the App Does
* Takes six inputs: Brand, Gender, Category, Sub-category, Rating and Rating count.
* Applies the same encoding and scaling used during training.
* Returns the estimated MRP in ₹ using the tuned SVR model.
* Shows the model's test R² (0.958) and MAE (₹309) for reference.

### App Files (`app/` folder)
| File | Description |
|------|-------------|
| `app.py` | The Streamlit application. |
| `requirements.txt` | Libraries needed to run the app. |
| `myntra_model.pkl`, `myntra_scaler.pkl`, `myntra_columns.pkl`, `myntra_options.pkl` | Saved model files. |

### Run the App Locally
```bash
cd ML-Part-3/app
pip install -r requirements.txt
streamlit run app.py
```

> The model was saved with scikit-learn 1.5.x, so `requirements.txt` keeps scikit-learn below version 1.6. Python 3.12 is recommended.

> The app gives an approximate MRP, not a guaranteed price.

---

## 💡 Key Insights
* Brand, gender, category, sub-category and ratings together can predict MRP well (R² 0.958).
* Cleaning the data (removing repeated rows and leaky columns) matters more than choosing a complex algorithm.
* Default settings can hide a model's real potential. Tuning took SVR from the worst model to the best.
* Plain Linear Regression came very close to the best model without any tuning, so simple models deserve a place in every comparison.
* The model gives an approximate MRP, not an exact one. Individual predictions can still miss by ₹700 or more.

### ⚠️ Limitations
* Only 655 unique products are behind the model.
* The test set has only 131 rows, so small gaps between models are close to noise.
* SVR was chosen using test scores, so the 0.958 R² is slightly optimistic.
* Fabric, style and season are not in the data.

---

## 🛠️ Technologies and Libraries Used
| Category | Technologies |
|----------|--------------|
| Programming Language | Python |
| Development Environment | Jupyter Notebook |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Preprocessing | One-Hot Encoding (`get_dummies`), StandardScaler |
| Machine Learning | Scikit-learn |
| Boosting Algorithm | XGBoost |
| Model Optimization | GridSearchCV |
| Model Evaluation | R² Score, MAE |
| Model Saving | Joblib |
| Web App and Deployment | Streamlit, Streamlit Community Cloud |

---

## 🚀 How to Run This Project

### Step 1: Clone the Repository
```bash
git clone https://github.com/Krunali23/Myntra-Product-Catalog-Analysis.git
```

### Step 2: Navigate to the ML Folder
```bash
cd Myntra-Product-Catalog-Analysis/ML-Part-3
```

### Step 3: Install Dependencies
```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost joblib jupyter streamlit
```

### Step 4: Open Jupyter Notebook
```bash
jupyter notebook
```

### Step 5: Run the Notebook
Open `Myntra_MRP_Prediction_ML.ipynb`.

Make sure the dataset file is available at the file path specified in the notebook.

Run the notebook cells sequentially to reproduce the complete Machine Learning workflow.

---

## 📁 Project Structure
```
ML-Part-3/
│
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

## 🔮 Future Enhancements
* Show an estimated price range along with the predicted MRP.
* Add more product details (fabric, style, season) to improve predictions.
* Use cross-validation for the final model comparison.
* Explore advanced feature engineering techniques.
* Part 4: Deep Learning.

---

## 👩‍💻 Author
**Krunali Pujari**

* GitHub: [Krunali23](https://github.com/Krunali23/)
* LinkedIn: [Krunali Pujari](https://www.linkedin.com/in/krunali-pujari-ab6355343/)

⭐ If you find this project useful, feel free to explore the repository and share your feedback.
