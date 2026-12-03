
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
import os
import plotly.io as pio

pio.templates.default = "plotly_dark"


# Page configuration
st.set_page_config(
    page_title="Customer Churn Analytics",
    page_icon="📊",
    layout="wide"
)

# Custom dashboard styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0B1220, #151B35);
    color: #F1F5F9;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background-color: #111827;
    min-width: 250px;
    max-width: 250px;
}

[data-testid="stSidebar"] a {
    color: #C4B5FD !important;
    text-decoration: none !important;
    font-size: 15px;
}

[data-testid="stSidebar"] a:hover {
    color: #FFFFFF !important;
}
h1 {
    color: #C4B5FD !important;
    font-size: 38px !important;
    font-weight: 800 !important;
}

h2 {
    color: #A78BFA !important;
    font-size: 28px !important;
    font-weight: 700 !important;
}

h3 {
    color: #DDD6FE !important;
    font-size: 21px !important;
    font-weight: 600 !important;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
p, label, .stMarkdown {
    color: #E2E8F0;
}


[data-testid="stMetric"] {
    background: linear-gradient(145deg, #202A44, #293858);
    border: 1px solid #475569;
    padding: 22px;
    border-radius: 16px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
    transition: transform 0.2s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #A78BFA;
    transform: translateY(-3px);
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #C4B5FD !important;
    font-weight: 800;
}

[data-testid="stMetricValue"] {
    color: #A78BFA;
}

div.stButton > button {
    background-color: #7C3AED;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 22px;
}

div.stButton > button:hover {
    background-color: #6D28D9;
    color: white;
}

[data-testid="stAlert"] p {
    color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# Sidebar Navigation
st.sidebar.title("📊 Churn Analytics")
st.sidebar.caption("Customer Intelligence Dashboard")

st.sidebar.divider()

st.sidebar.markdown("### Navigation")

st.sidebar.markdown("""
- [🏠 Dashboard Overview](#customer-churn-analytics-dashboard)
- [👥 Customer Analysis](#customer-analysis)
- [🔍 Churn Insights](#churn-insights)
- [🤖 Churn Prediction](#customer-churn-prediction)
- [📈 Model Performance](#model-performance)
- [💡 Business Recommendations](#business-recommendations)
""")

st.sidebar.divider()

st.sidebar.markdown("**Technologies Used**")
st.sidebar.caption("Python | Streamlit | Pandas | Plotly | Scikit-learn")

st.sidebar.divider()
st.sidebar.caption("Customer Churn Prediction Project")


# Load customer dataset
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(
    BASE_DIR, "data", "WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

df = pd.read_csv(DATA_PATH)

# Dashboard title
st.title("📊 Customer Churn Analytics Dashboard")
st.markdown("### Understand customers. Analyse churn. Improve retention.")

st.divider()

# Calculate customer statistics
total_customers = len(df)
churned_customers = (df["Churn"] == "Yes").sum()
retained_customers = (df["Churn"] == "No").sum()
churn_rate = churned_customers / total_customers * 100
retention_rate = retained_customers / total_customers * 100

# Display metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned_customers:,}")
col3.metric("Retention Rate", f"{retention_rate:.1f}%")
col4.metric("Churn Rate", f"{churn_rate:.1f}%")

st.divider()

# Churn distribution
st.subheader("Customer Churn Distribution")

churn_data = df["Churn"].value_counts().reset_index()
churn_data.columns = ["Customer Status", "Count"]

fig = px.pie(
    churn_data,
    names="Customer Status",
    values="Count",
    hole=0.5,
    title="Churned vs Retained Customers"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# Customer Analysis
st.header("👥 Customer Analysis")

col1, col2 = st.columns(2)

# Customers by Contract Type
contract_data = df["Contract"].value_counts().reset_index()
contract_data.columns = ["Contract Type", "Customers"]

fig1 = px.bar(
    contract_data,
    x="Contract Type",
    y="Customers",
    color="Contract Type",
    title="Customers by Contract Type",
    text="Customers"
)

col1.plotly_chart(fig1, use_container_width=True)

# Churn Rate by Contract Type
churn_contract = (
    df.groupby("Contract")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Rate")
)

fig2 = px.bar(
    churn_contract,
    x="Contract",
    y="Churn Rate",
    color="Contract",
    title="Churn Rate by Contract Type",
    text_auto=".1f"
)

col2.plotly_chart(fig2, use_container_width=True)

st.divider()

# Churn Insights
st.header("🔍 Churn Insights")

payment_churn = (
    df.groupby("PaymentMethod")["Churn"]
    .apply(lambda x: (x == "Yes").mean() * 100)
    .reset_index(name="Churn Rate")
    .sort_values("Churn Rate", ascending=False)
)

fig3 = px.bar(
    payment_churn,
    x="PaymentMethod",
    y="Churn Rate",
    color="Churn Rate",
    title="Churn Rate by Payment Method",
    text_auto=".1f",
    color_continuous_scale="Blues"
)

fig3.update_layout(xaxis_title="Payment Method", yaxis_title="Churn Rate (%)")

st.plotly_chart(fig3, use_container_width=True)


st.divider()


# Churn Prediction
st.header("🤖 Customer Churn Prediction")
st.write("Enter customer details to estimate churn probability.")

# Load saved model files
MODEL_PATH = os.path.join(BASE_DIR, "models", "churn_model.pkl")
SCALER_PATH = os.path.join(BASE_DIR, "models", "scaler.pkl")
FEATURE_PATH = os.path.join(BASE_DIR, "models", "feature_names.pkl")

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
feature_names = joblib.load(FEATURE_PATH)

# Customer input fields
col1, col2 = st.columns(2)

with col1:
    tenure = st.slider("Tenure (months)", 0, 72, 12)
    monthly_charges = st.number_input(
        "Monthly Charges", min_value=0.0, value=70.0
    )
    total_charges = st.number_input(
        "Total Charges", min_value=0.0, value=840.0
    )
    senior_citizen = st.selectbox("Senior Citizen", [0, 1])

with col2:
    contract = st.selectbox(
        "Contract",
        ["Month-to-month", "One year", "Two year"]
    )
    internet_service = st.selectbox(
        "Internet Service",
        ["DSL", "Fiber optic", "No"]
    )
    payment_method = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )
    paperless_billing = st.selectbox(
        "Paperless Billing", ["Yes", "No"]
    )

st.divider()

# Prediction button
if st.button("🔮 Predict Churn", use_container_width=True):

    input_data = pd.DataFrame(
        0, index=[0], columns=feature_names
    )

    input_data["tenure"] = tenure
    input_data["MonthlyCharges"] = monthly_charges
    input_data["TotalCharges"] = total_charges
    input_data["SeniorCitizen"] = senior_citizen

    if contract == "One year":
        input_data["Contract_One year"] = 1
    elif contract == "Two year":
        input_data["Contract_Two year"] = 1

    if internet_service == "Fiber optic":
        input_data["InternetService_Fiber optic"] = 1
    elif internet_service == "No":
        input_data["InternetService_No"] = 1

    if payment_method == "Credit card (automatic)":
        input_data["PaymentMethod_Credit card (automatic)"] = 1
    elif payment_method == "Electronic check":
        input_data["PaymentMethod_Electronic check"] = 1
    elif payment_method == "Mailed check":
        input_data["PaymentMethod_Mailed check"] = 1

    if paperless_billing == "Yes":
        input_data["PaperlessBilling_Yes"] = 1

    scaled_input = scaler.transform(input_data)
    probability = model.predict_proba(scaled_input)[0][1]

    st.subheader("Prediction Result")

    st.metric(
        "Customer Churn Probability",
        f"{probability * 100:.2f}%"
    )

    if probability >= 0.5:
        st.markdown("""
        <div style="
            background-color:#51252D;
            color:#FFFFFF;
            padding:20px;
            border-radius:12px;
            font-size:17px;
            font-weight:bold;">
            ⚠️ High churn risk: This customer is predicted to leave.
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div style="
            background-color:#174B3A;
            color:#FFFFFF;
            padding:20px;
            border-radius:12px;
            font-size:17px;
            font-weight:bold;">
            ✅ Lower churn risk: This customer is predicted to stay.
        </div>
        """, unsafe_allow_html=True)

    st.caption(
        "Prediction is based on the saved Logistic Regression model "
        "using a 0.5 probability threshold."
    )

# Model Performance
st.header("📈 Model Performance")

RESULTS_PATH = os.path.join(
    BASE_DIR, "data", "final_model_comparison.csv"
)

results = pd.read_csv(RESULTS_PATH)

st.subheader("Compare Machine Learning Models")

fig4 = px.bar(
    results,
    x="Approach",
    y=["Accuracy", "Precision", "Recall", "F1 Score"],
    barmode="group",
    title="Model Performance Comparison",
    labels={"value": "Score", "variable": "Metric"},
    color_discrete_sequence=["#A78BFA", "#38BDF8", "#34D399", "#FBBF24"]
)

fig4.update_layout(
    yaxis_range=[0, 1],
    xaxis_title="Model",
    yaxis_title="Performance Score"
)

st.plotly_chart(fig4, use_container_width=True)

st.subheader("Detailed Performance Results")
st.dataframe(
    results.style.format({
        "Accuracy": "{:.2%}",
        "Precision": "{:.2%}",
        "Recall": "{:.2%}",
        "F1 Score": "{:.2%}"
    }),
    use_container_width=True
)


st.divider()

# Business Recommendations
st.header("💡 Business Recommendations")

st.markdown(
    "Use the customer churn analysis to identify areas "
    "where retention efforts may be useful."
)

# Highest churn contract
highest_contract = churn_contract.loc[
    churn_contract["Churn Rate"].idxmax()
]

# Highest churn payment method
highest_payment = payment_churn.loc[
    payment_churn["Churn Rate"].idxmax()
]

col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Contract Insight")
    st.metric(
        "Highest Churn Contract",
        highest_contract["Contract"]
    )
    st.write(
        f"Churn rate: {highest_contract['Churn Rate']:.1f}%"
    )
    st.write(
        "Recommendation: Consider retention offers "
        "and incentives that encourage longer-term contracts."
    )

with col2:
    st.subheader("💳 Payment Insight")
    st.metric(
        "Highest Churn Payment Method",
        highest_payment["PaymentMethod"]
    )
    st.write(
        f"Churn rate: {highest_payment['Churn Rate']:.1f}%"
    )
    st.write(
        "Recommendation: Investigate payment-related "
        "customer concerns and offer convenient payment options."
    )

st.markdown("""
<div style="
    background-color: #263653;
    color: white;
    padding: 18px;
    border-radius: 10px;
    border-left: 5px solid #A78BFA;
    font-size: 15px;
">
<b>Important Note</b><br><br>
These recommendations are based on observed customer patterns.
They do not prove that contract or payment method causes churn.
</div>
""", unsafe_allow_html=True)