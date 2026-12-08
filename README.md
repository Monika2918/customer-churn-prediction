# Customer Churn Prediction

## About the Project

This project focuses on predicting customer churn using Python and Machine Learning.

Customer churn happens when a customer stops using a company's services. In this project, I used the IBM Telco Customer Churn dataset to understand customer behaviour, identify churn patterns and build machine learning models to predict customers who may leave.

I also developed an interactive dashboard using Streamlit to visualize customer data, explore churn insights and generate churn predictions.

## Objectives

- Understand customer data through exploratory data analysis.
- Clean and prepare the dataset.
- Identify patterns related to customer churn.
- Build and evaluate machine learning models.
- Compare model performance using different evaluation metrics.
- Predict whether a customer is likely to churn.
- Present insights through an interactive dashboard.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Streamlit
- Plotly
- Joblib

## Dataset

I used the IBM Telco Customer Churn dataset.

The dataset contains 7,043 customer records and 21 columns, including:

- Gender and senior citizen status
- Tenure
- Monthly and total charges
- Contract type
- Internet services
- Payment methods
- Churn status

  ### Processed Dataset Details

- Original records: 7,043
- Records after preprocessing: 7,032
- Input features after encoding: 30
- Target variable: `Churn`

## Work Done

1. Loaded and explored the dataset.
2. Checked missing values and duplicate records.
3. Cleaned the TotalCharges column.
4. Removed the customer ID column.
5. Converted categorical columns into numerical values.
6. Split the data into training and testing sets.
7. Applied feature scaling.
8. Trained different machine learning models.
9. Compared model performance.
10. Experimented with different classification thresholds.
11. Handled class imbalance using class weights.
12. Analyzed feature importance.
13. Saved the trained model, scaler and feature names.
14. Developed an interactive Streamlit dashboard.

## Models Used

- Logistic Regression
- Decision Tree
- Random Forest
- Logistic Regression with threshold tuning
- Logistic Regression with balanced class weights

## Model Results

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 80.38% | 64.76% | 57.49% | 60.91% |
| Logistic Regression (Threshold 0.3) | 74.34% | 51.17% | 75.94% | 61.14% |
| Decision Tree | 71.64% | 46.61% | 45.99% | 46.30% |
| Random Forest | 78.82% | 62.34% | 51.34% | 56.31% |
| Weighted Logistic Regression | 72.64% | 49.09% | 79.68% | 60.75% |

## Dashboard Features

The project includes an interactive dashboard built using Streamlit.

Main features:

- **Customer Overview:** Displays total customers, churned customers, retention rate and churn rate.
- **Customer Analysis:** Visualizes customer distribution and churn rates by contract type.
- **Churn Insights:** Analyzes churn patterns across different payment methods.
- **Churn Prediction:** Accepts customer details and predicts churn probability using the saved Logistic Regression model.
- **Model Performance:** Compares accuracy, precision, recall and F1 scores.
- **Business Recommendations:** Displays insights based on observed customer churn patterns.
- > **Note:** The current prediction interface uses selected customer inputs, while some model features are assigned default values. The prediction interface can be improved further by collecting all model features.

## Some Observations

- Customers with month-to-month contracts had a higher churn rate.
- Customers with shorter tenure were more likely to churn.
- Customers who churned had higher average monthly charges.
- Changing the classification threshold increased churn recall.
- Class weighting also helped identify more churn customers.

## Project Structure

```text
customer-churn-prediction/
│
├── data/
│   ├── WA_Fn-UseC_-Telco-Customer-Churn.csv
│   ├── final_model_comparison.csv
│   └── other processed datasets and results
│
├── models/
│   ├── churn_model.pkl
│   ├── scaler.pkl
│   └── feature_names.pkl
│
├── notebooks/
│   └── Customer_Churn_Prediction.ipynb
│
├── src/
│   └── app.py
│
├── visualizations/
│   └── feature_importance.png
│
├── PROJECT_PROGRESS.md
├── .gitignore
└── README.md
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Monika2918/customer-churn-prediction.git
```

### 2. Open the project folder

```bash
cd customer-churn-prediction
```

### 3. Install the required libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn jupyter streamlit plotly joblib
```

### 4. Run the Streamlit dashboard

```bash
python -m streamlit run src/app.py
```

The dashboard will open in your browser.

### 5. Run the Jupyter Notebook

```bash
jupyter notebook
```

Open `notebooks/Customer_Churn_Prediction.ipynb` and run the cells.

## Conclusion

Through this project, I learned how to work with customer data, perform data preprocessing, train machine learning models and evaluate their performance.

I also understood the importance of precision, recall and F1 score when working with imbalanced datasets.

Developing the Streamlit dashboard helped me apply machine learning concepts in an interactive application and present analytical insights in a more understandable way.

**Project Status:** Completed – Initial Streamlit Dashboard Version
