import streamlit as st
import pandas as pd
import numpy as np
import joblib
import plotly.express as px

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Smart Loan Risk Analyzer",
    page_icon="💰",
    layout="wide"
)

# ---------------- LOAD MODEL ----------------

model = joblib.load('loan_risk_model.pkl')
model_columns = joblib.load(
    'model_columns.pkl'
)

# ---------------- CUSTOM CSS ----------------

st.markdown(
    """
    <style>

    .main {
        background-color: #0E1117;
        color: white;
    }

    .stButton>button {
        background: linear-gradient(90deg,#00C9FF,#92FE9D);
        color: black;
        border-radius: 10px;
        height: 50px;
        width: 100%;
        font-size: 20px;
        font-weight: bold;
    }

    .risk-box {
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        font-size: 24px;
        font-weight: bold;
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- TITLE ----------------

st.title("💰 Smart Loan Risk & Financial Behavior Analyzer")

st.markdown(
    "AI-Powered Loan Risk Prediction System"
)

# ---------------- SIDEBAR ----------------

st.sidebar.header("Customer Financial Details")

loan_amnt = st.sidebar.slider(
    "Loan Amount",
    1000,
    50000,
    10000
)

term = st.sidebar.selectbox(
    "Loan Term",
    [36, 60]
)

int_rate = st.sidebar.slider(
    "Interest Rate",
    5.0,
    35.0,
    12.5
)

installment = st.sidebar.slider(
    "Installment",
    50,
    2000,
    300
)

annual_inc = st.sidebar.slider(
    "Annual Income",
    10000,
    300000,
    60000
)

emp_length = st.sidebar.slider(
    "Employment Length",
    0,
    10,
    5
)

home_ownership = st.sidebar.selectbox(
    "Home Ownership",
    ['MORTGAGE','OWN','RENT']
)

verification_status = st.sidebar.selectbox(
    "Verification Status",
    ['Verified','Source Verified','Not Verified']
)

purpose = st.sidebar.selectbox(
    "Loan Purpose",
    [
        'credit_card',
        'debt_consolidation',
        'home_improvement',
        'major_purchase'
    ]
)

# Financial Metrics

dti = st.sidebar.slider(
    "Debt-To-Income Ratio",
    0.0,
    40.0,
    15.0
)

revol_util = st.sidebar.slider(
    "Revolving Utilization",
    0.0,
    100.0,
    30.0
)

open_acc = st.sidebar.slider(
    "Open Accounts",
    1,
    50,
    10
)

pub_rec = st.sidebar.slider(
    "Public Records",
    0,
    10,
    0
)

# ---------------- FEATURE ENGINEERING ----------------

financial_score = annual_inc / (dti + 1)
emi_burden = installment / annual_inc
loan_income_ratio = loan_amnt / annual_inc

# ---------------- INPUT DATAFRAME ----------------

input_data = pd.DataFrame({

    'loan_amnt':[loan_amnt],
    'term':[term],
    'int_rate':[int_rate],
    'installment':[installment],
    'emp_length':[emp_length],
    'annual_inc':[annual_inc],
    'dti':[dti],
    'delinq_2yrs':[0],
    'inq_last_6mths':[1],
    'open_acc':[open_acc],
    'pub_rec':[pub_rec],
    'revol_bal':[5000],
    'revol_util':[revol_util],
    'total_acc':[20],
    'tot_cur_bal':[40000],
    'total_rev_hi_lim':[50000],
    'avg_cur_bal':[4000],
    'bc_util':[30],
    'percent_bc_gt_75':[10],
    'pub_rec_bankruptcies':[0],

    'financial_score':[financial_score],
    'emi_burdan':[emi_burden],
    'loan_income_ratio':[loan_income_ratio],

    'sub_grade':['C1'],
    'home_ownership':[home_ownership],
    'verification_status':[verification_status],
    'purpose':[purpose]

})
input_data = pd.get_dummies(input_data)
input_data = input_data.reindex(
    columns=model_columns,
    fill_value=0
)
#PREDICTION

if st.button("Analyze Loan Risk"):

    prediction = model.predict(input_data)[0]

    probability = model.predict_proba(input_data)[0][1]

    st.subheader("Prediction Result")

    if prediction == 1:

        st.markdown(
            f"""
            <div class='risk-box' style='background-color:#ff4b4b;'>
            ⚠ HIGH RISK CUSTOMER<br><br>
            Risk Probability: {probability:.2%}
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"""
            <div class='risk-box' style='background-color:#00C853;'>
            ✅ SAFE CUSTOMER<br><br>
            Risk Probability: {probability:.2%}
            </div>
            """,
            unsafe_allow_html=True
        )

    # Financial Analysis

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Financial Score",
        round(financial_score,2)
    )

    col2.metric(
        "EMI Burden",
        round(emi_burden,4)
    )

    col3.metric(
        "Loan Ratio",
        round(loan_income_ratio,4)
    )

    # Risk Gauge Chart

    fig = px.pie(
        values=[probability,1-probability],
        names=['Risk','Safe'],
        title='Risk Distribution'
    )

    st.plotly_chart(fig)

#\FOOTER\

st.markdown("---")

st.markdown(
    "Built with ❤️ using Machine Learning & Streamlit"
)

