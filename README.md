# 🏦 Smart Lender - Loan Approval Prediction

## 📌 Project Overview

Smart Lender is a Machine Learning project that predicts whether a loan application will be approved based on applicant details. This project helps automate the loan approval process by analyzing applicant information and using trained ML models to make predictions.

---

## 🎯 Problem Statement

Banks receive thousands of loan applications every day. Manually reviewing every application is time-consuming. This project uses Machine Learning to predict loan approval based on customer details, making the process faster and more consistent.

---

## 📊 Dataset

The dataset contains **614 loan applications** with **13 features**, including:

- Gender
- Married
- Dependents
- Education
- Self Employed
- Applicant Income
- Coapplicant Income
- Loan Amount
- Loan Amount Term
- Credit History
- Property Area
- Loan Status (Target)

---

## 🧹 Data Preprocessing

The following preprocessing steps were performed:

- Missing value handling
- Label Encoding
- Feature Selection
- Train-Test Split

---

## 📈 Exploratory Data Analysis

The project includes:

- Loan approval distribution
- Gender-wise loan approval
- Applicant income distribution
- Correlation heatmap

---

## 🤖 Machine Learning Models

The following models were trained:

- Decision Tree
- K-Nearest Neighbors (KNN)
- Random Forest
- XGBoost

---

## 📊 Model Performance

| Model | Accuracy |
|--------|----------|
| Decision Tree | 69.10% |
| KNN | 57.72% |
| Random Forest | 75.61% |
| XGBoost | 75.61% |

**Best Model:** XGBoost

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- XGBoost
- Google Colab

---

## 📂 Project Files

```
Smart_Lender.ipynb
loan_prediction_dataset.csv
smart_lender_model.pkl
smart_lender_model.json
requirements.txt
README.md
```

---

## 🚀 How to Run

1. Clone the repository.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Open the notebook in Google Colab or Jupyter Notebook.
4. Run all cells to train the model.
5. Use the saved model for prediction.

---

## 👨‍💻 Team Members

- Ramadugu Bhagyalakshmi (Team Lead)
- Rachabanti Geetharani
- John Banion Kodru
- Veera Narayana Medikonda
- Neha Kosanam

---

## ⭐ Future Improvements

- Build a web application using Streamlit
- Hyperparameter tuning
- Deploy the model online
- Improve prediction accuracy
