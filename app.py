# app.py
from flask import Flask, render_template, request
import pickle

app = Flask(__name__, static_url_path='/static')

# Load the model
model_path = 'model.pkl'
with open(model_path, 'rb') as file:
    model = pickle.load(file)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Extracting input values from the form
        gender = int(request.form['gender'])
        married = int(request.form['married'])
        dependents = int(request.form['dependents'])
        education = int(request.form['education'])
        self_employed = int(request.form['self_employed'])
        applicant_income = int(request.form['applicant_income'])
        coapplicant_income = float(request.form['coapplicant_income'])
        loan_amount = float(request.form['loan_amount'])
        loan_amount_term = float(request.form['loan_amount_term'])
        credit_history = float(request.form['credit_history'])
        property_area = int(request.form['property_area'])

        # Making prediction
        prediction = model.predict([[gender, married, dependents, education, self_employed,
                                     applicant_income, coapplicant_income, loan_amount,
                                     loan_amount_term, credit_history, property_area]])[0]

        # Mapping prediction to human-readable format
        result = "Approved" if prediction == 1 else "Not Approved"

        return render_template('result.html', prediction=result)

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True)
