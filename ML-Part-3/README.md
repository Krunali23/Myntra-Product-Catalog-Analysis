
# Part 3: Machine Learning (MRP Prediction)

## Overview
This part uses Machine Learning to predict the MRP of products in the Myntra Product Catalog dataset. The project starts with 1,500 product listings, removes repeated rows, and uses the 655 unique products to train and compare regression models.

## Objectives
* Clean the data and remove columns that would leak the answer.
* Remove repeated rows before splitting the data.
* Encode categorical columns using One-Hot Encoding.
* Split the data into 80% training and 20% testing sets and scale the features.
* Compare 8 regression models: Linear Regression, Decision Tree, Random Forest, Gradient Boosting, AdaBoost, XGBoost, SVR and KNN.
* Tune the models using GridSearchCV.
* Evaluate the models using R² and MAE and check for overfitting.
* Compare actual and predicted MRP and save the final model.

## Files
* `Myntra_MRP_Prediction_ML.ipynb` — Notebook with cleaning, modelling, tuning and evaluation.
* `Myntra_MRP_ML_Presentation.pptx` — Presentation with the workflow, results and insights.
* `myntra_model.pkl`, `myntra_scaler.pkl`, `myntra_columns.pkl`, `myntra_options.pkl` — Saved model files.

## Tools Used
* Python
* Pandas, NumPy
* scikit-learn, XGBoost
* Matplotlib, Seaborn
* Jupyter Notebook

## Key Insights
* 845 of the 1,500 rows were repeats, so 655 unique products were used for modelling.
* Selling_Price and Discount_Pct were removed because they would leak the MRP.
* Default SVR scored an R² of -0.029, and tuning raised it to 0.958, making it the best model.
* Tuned SVR has an average error of ₹309 (about 8.09% on the test set).
* Linear Regression, with no tuning, came very close with an R² of 0.951.
* Tuning helped SVR, KNN and AdaBoost the most.

## ML Concepts Covered
Data Cleaning, Duplicate Removal, One-Hot Encoding, Train-Test Split, StandardScaler, Regression Models, Hyperparameter Tuning (GridSearchCV), R², MAE, Overfitting Check and Model Saving (joblib).
