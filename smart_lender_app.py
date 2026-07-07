from flask import Flask, render_template, request
from xgboost import XGBClassifier
import numpy as np

app = Flask(__name__)

model = XGBClassifier()
model.load_model('smart_lender_model.json')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    gender = 1 if request.form['gender'] == 'Male' else 0
    married = 1 if request.form['married'] == 'Yes' else 0
    dependents = int(request.form['dependents'])
    education = 0 if request.form['education'] == 'Graduate' else 1
    self_employed = 1 if request.form['self_employed'] == 'Yes' else 0
    applicant_income = float(request.form['applicant_income'])
    coapplicant_income = float(request.form['coapplicant_income'])
    loan_amount = float(request.form['loan_amount'])
    loan_term = float(request.form['loan_term'])
    credit_history = float(request.form['credit_history'])
    property_area = request.form['property_area']
    property_area = {'Rural': 0, 'Semiurban': 1, 'Urban': 2}[property_area]

    features = np.array([[gender, married, dependents, education, self_employed,
                           applicant_income, coapplicant_income, loan_amount,
                           loan_term, credit_history, property_area]])

    prediction = model.predict(features)[0]
    result = "Loan Approved ✅" if prediction == 1 else "Loan Rejected ❌"

    return render_template('index.html', prediction_text=result)

if __name__ == '__main__':
    app.run(debug=True)