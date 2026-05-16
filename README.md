💰 Smart Loan Risk & Financial Behavior Analyzer

An AI-powered Machine Learning web application that predicts whether a loan applicant is a Safe Customer or a High-Risk Customer based on financial and credit-related information.

Built using:

Python
Scikit-learn
XGBoost
Streamlit
Pandas
Machine Learning Pipelines
🚀 Live Features

✅ Loan Risk Prediction
✅ Financial Behavior Analysis
✅ Risk Probability Score
✅ Interactive Streamlit Dashboard
✅ Feature Engineering
✅ ML Pipeline Integration
✅ Beautiful User Interface
✅ Real-Time Predictions

📌 Problem Statement

Financial institutions face major losses due to risky loan approvals and customer defaults.

This project helps analyze:

Customer financial behavior
Credit utilization
Debt-to-income ratio
Loan repayment risk

The model predicts whether a customer is:

0 → Safe Customer
1 → High-Risk Customer
🧠 Machine Learning Workflow
Dataset
   ↓
Data Cleaning
   ↓
Feature Engineering
   ↓
Encoding
   ↓
Train-Test Split
   ↓
Scaling
   ↓
SMOTE
   ↓
Pipeline
   ↓
Model Training
   ↓
Prediction
   ↓
Deployment
📂 Dataset

Dataset Source:

Lending Club Loan Dataset from Kaggle

Features used:

Feature	Description
loan_amnt	Loan amount requested
int_rate	Interest rate
annual_inc	Annual income
dti	Debt-to-income ratio
revol_util	Revolving utilization
total_acc	Total credit accounts
bc_util	Bankcard utilization
pub_rec_bankruptcies	Bankruptcy history
sub_grade	Loan risk sub-grade
purpose	Purpose of loan
⚙️ Feature Engineering

Custom engineered features:

Financial Score
financial_score = annual_inc / (dti + 1)
EMI Burden
emi_burden = installment / annual_inc
Loan Income Ratio
loan_income_ratio = loan_amnt / annual_inc
🛠 Technologies Used
Technology  Purpose
Python      Programming Language
Pandas      Data Processing
NumPy       Numerical Computing
Scikit-learn       Machine Learning
XGBoost     Advanced Boosting Model
Imbalanced-learn  SMOTE Balancing
Streamlit   Web Deployment
Plotly	Interactive Charts
Joblib	Model Saving
📊 Machine Learning Models

Models experimented:

Logistic Regression
Random Forest Classifier
XGBoost Classifier

Final deployed model:

Random Forest + SMOTE + Pipeline
📈 Model Performance
Metric	Score
Accuracy	64%
Precision	64%
Recall	65%
F1-Score	64%

This project uses a real-world imbalanced financial dataset, making prediction significantly harder than beginner datasets.

🖥 User Interface

The Streamlit dashboard provides:

Interactive sidebar inputs
Risk probability prediction
Financial score visualization
Customer risk analysis
Modern dark-themed UI
📦 Installation
Clone Repository
git clone YOUR_GITHUB_REPOSITORY_LINK
Open Project Folder
cd smart-loan-risk-analyzer
Install Requirements
pip install -r requirements.txt
▶️ Run Application
streamlit run app.py
📁 Project Structure
smart-loan-risk-analyzer/
│
├── app.py
├── loan_risk_model.pkl
├── model_columns.pkl
├── requirements.txt
├── README.md
├── loan_cleaned_40k.csv
└── notebook.ipynb
🔥 Future Improvements

Planned improvements:

XGBoost deployment
Explainable AI (SHAP)
PDF financial reports
Authentication system
Database integration
Cloud deployment
Loan recommendation system
🌐 Deployment

This project can be deployed using:

Streamlit Cloud
Render
Railway
Hugging Face Spaces
📸 Screenshots

Add screenshots of:

Home page
Prediction dashboard
Risk analysis result
Charts and graphs
👨‍💻 Author

Sumit Jain

Machine Learning & AI Enthusiast

⭐ Conclusion

This project demonstrates:

End-to-End Machine Learning Pipeline
Financial Risk Analysis
Feature Engineering
Imbalanced Data Handling
Streamlit Deployment
Real-world FinTech Analytics

The application provides an industry-style AI solution for loan risk prediction and financial behavior analysis.

I created a professional README for your project including:

Project overview
ML workflow
Features
Tech stack
Installation steps
Deployment instructions
Model performance
Future improvements
Folder structure
Resume-quality formatting

You can directly use it as your GitHub README.md.