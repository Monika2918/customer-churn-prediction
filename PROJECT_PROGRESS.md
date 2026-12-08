# Customer Churn Prediction – Project Progress

## 1. PROJECT OVERVIEW

Customer Churn Prediction is a Machine Learning project that aims to identify customers who are likely to stop using a company's services.

The project uses the IBM Telco Customer Churn dataset to understand customer behaviour, identify patterns associated with churn, train classification models, and build a simple prediction dashboard.

## 2. PROJECT OBJECTIVES

- Understand customer behaviour using Exploratory Data Analysis (EDA).
- Clean and preprocess the dataset.
- Identify factors associated with customer churn.
- Perform feature engineering.
- Build and train Machine Learning classification models.
- Evaluate and compare model performance.
- Save the selected trained model.
- Develop an interactive customer churn prediction dashboard.
- Document the project and publish it on GitHub.

## 3. DATASET INFORMATION

- **Dataset:** IBM Telco Customer Churn Dataset
- **Original records:** 7,043
- **Original columns:** 21
- **Target variable:** `Churn`
- **Records after preprocessing:** 7,032
- **Input features after encoding:** 30

### Dataset Features

- Customer demographics
- Customer tenure
- Internet and phone services
- Contract information
- Payment methods
- Monthly charges
- Total charges
- Customer churn status

## 4. TECHNOLOGIES AND LIBRARIES

### Programming Language
- Python

### Development Environment
- Jupyter Notebook

### Python Libraries
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Plotly
- Joblib

### Version Control
- Git and GitHub

## 5. PROJECT WORKFLOW – 10 DAYS

### DAY 1: PROJECT SETUP AND DATASET COLLECTION
- Created the project folder structure.
- Set up the development environment.
- Installed the required Python libraries.
- Downloaded the IBM Telco Customer Churn dataset.
- Loaded the dataset using Pandas.
- Inspected the dataset.

**Status:** Completed

### DAY 2: EXPLORATORY DATA ANALYSIS (EDA)
- Studied the dataset structure.
- Generated descriptive statistics.
- Identified missing values.
- Analyzed the target variable distribution.
- Studied customer churn by contract type.
- Analyzed customer tenure and monthly charges.
- Created visualizations to understand customer behaviour.

**Status:** Completed

### DAY 3: DATA CLEANING AND PREPROCESSING
- Created a working copy of the original dataset.
- Converted `TotalCharges` into numerical format.
- Identified and handled missing values.
- Removed 11 records with missing `TotalCharges` values.
- Removed the unnecessary `customerID` column.
- Separated input features and target variable.
- Converted the target variable into numerical labels.
- Applied One-Hot Encoding to categorical features.
- Saved the processed feature and target datasets.

**Status:** Completed

### DAY 4: FEATURE ENGINEERING AND DATA PREPARATION
- Reviewed the processed input features.
- Loaded the processed feature and target datasets.
- Split the dataset into training and testing sets.
- Used stratified sampling to maintain class distribution.
- Applied StandardScaler for feature scaling.
- Transformed training and testing features.
- Verified the scaled feature values.

**Status:** Completed

### DAY 5: LOGISTIC REGRESSION MODEL
- Understood supervised learning and classification.
- Created a Logistic Regression model using Scikit-learn.
- Trained the model using training data.
- Generated predictions on test data.
- Evaluated the model using classification metrics.
- Achieved an initial test accuracy of approximately 80.38%.

**Status:** Completed

### DAY 6: ADDITIONAL MACHINE LEARNING MODELS
- Trained a Decision Tree classifier.
- Trained a Random Forest classifier.
- Generated predictions using both models.
- Compared their performance with Logistic Regression.

**Status:** Completed

### DAY 7: MODEL EVALUATION AND COMPARISON
- Evaluated models using accuracy, precision, recall and F1-score.
- Analyzed confusion matrices.
- Compared the performance of different classification models.
- Studied false positives and false negatives.
- Reviewed the impact of different classification thresholds.

**Status:** Completed

### DAY 8: MODEL IMPROVEMENT
- Studied class imbalance in the dataset.
- Experimented with class weighting.
- Compared different prediction thresholds.
- Evaluated model performance after these changes.
- Reviewed feature importance.
- Selected Logistic Regression for the initial prediction application.

**Status:** Completed

### DAY 9: PREDICTION SYSTEM AND VISUALIZATIONS
- Saved the trained model.
- Saved the scaler and feature names.
- Developed an interactive Streamlit application.
- Added customer input fields for churn prediction.
- Integrated the saved model into the application.
- Displayed churn probability and prediction results.
- Created interactive visualizations using Plotly.
- Added customer and churn analysis sections.

**Status:** Completed – Initial Dashboard Version

### DAY 10: DOCUMENTATION AND GITHUB
- Organized the project files and folders.
- Prepared project documentation.
- Updated the project README.
- Documented the model comparison results.
- Prepared the Streamlit application for execution.
- Organized the project for GitHub presentation.

**Status:** Documentation and GitHub upload completed – Final testing and review pending

## 6. DATA PREPROCESSING SUMMARY

The preprocessing workflow includes:

- Handling missing values in `TotalCharges`.
- Removing the `customerID` identifier.
- Converting categorical variables into numerical features.
- Encoding the target variable.
- Preparing separate feature and target datasets.
- Applying feature scaling.

### Processed Dataset Details

| Description | Value |
|---|---:|
| Customer records | 7,032 |
| Input features | 30 |
| No churn | 5,163 |
| Churn | 1,869 |

## 7. MODEL PERFORMANCE COMPARISON

The following results were obtained during model evaluation:

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Logistic Regression | 80.38% | 64.76% | 57.49% | 60.91% |
| Decision Tree | 71.64% | 46.61% | 45.99% | 46.30% |
| Random Forest | 78.82% | 62.34% | 51.34% | 56.31% |

Additional experiments were performed using different classification thresholds and class weighting.

**Initial selected model:** Logistic Regression

**Reason:** It achieved the highest accuracy among the compared models and provided a suitable starting point for the prediction application.

## 8. SAVED MODEL FILES

The following model artifacts were saved:

- `churn_model.pkl` – Trained Logistic Regression model.
- `scaler.pkl` – Saved StandardScaler.
- `feature_names.pkl` – Saved input feature names.

These files are used by the Streamlit application to generate predictions.

## 9. STREAMLIT DASHBOARD FEATURES

The project includes an interactive dashboard developed using Streamlit and Plotly.

### Dashboard Sections

- **Customer Overview:** Displays customer count and churn statistics.
- **Churn Distribution:** Visualizes churned and retained customers.
- **Customer Analysis:** Examines churn patterns across contract types.
- **Churn Insights:** Displays churn patterns by payment method.
- **Churn Prediction:** Accepts customer details and predicts churn probability.
- **Model Performance:** Displays model comparison results.
- **Business Recommendations:** Presents insights based on the dataset analysis.

**Note:** The current prediction interface uses selected customer inputs. Some model features are assigned default values, so the prediction interface can be improved further.

## 10. PROJECT FOLDER STRUCTURE

```text
customer-churn-prediction/
│
├── data/
│   ├── .gitkeep
│   ├── X_processed.csv
│   ├── y_processed.csv
│   ├── feature_importance.csv
│   ├── final_model_comparison.csv
│   ├── model_comparison.csv
│   ├── threshold_comparison.csv
│   └── weighted_model_results.csv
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
├── README.md
└── PROJECT_PROGRESS.md
```

## 11. LEARNING OUTCOMES

- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- Feature engineering.
- Categorical encoding.
- Classification algorithms.
- Training and testing datasets.
- Model evaluation.
- Class imbalance handling.
- Classification threshold experimentation.
- Model saving and loading.
- Streamlit application development.
- Interactive data visualization.
- GitHub project management.

## 12. CURRENT PROJECT STATUS

**Completed:**
- Day 1: Project Setup and Dataset Collection
- Day 2: Exploratory Data Analysis
- Day 3: Data Cleaning and Preprocessing
- Day 4: Feature Engineering and Data Preparation
- Day 5: Logistic Regression Model
- Day 6: Additional Machine Learning Models
- Day 7: Model Evaluation and Comparison
- Day 8: Model Improvement Experiments
- Day 9: Initial Streamlit Prediction Dashboard

**In Progress:**
- Day 10: Final Documentation and GitHub Updates
- Final project review and presentation preparation

### Current Model

- **Algorithm:** Logistic Regression
- **Initial Test Accuracy:** 80.38%
- **Saved Model:** `churn_model.pkl`
- **Application:** Streamlit Dashboard

### Future Improvements

- Improve the prediction interface by including the remaining model features.
- Test the prediction system with more customer scenarios.
- Improve model evaluation and validation.
- Deploy the Streamlit application.
- Add screenshots and a project demonstration to GitHub.
