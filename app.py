from flask import Flask, render_template, request, jsonify
import numpy as np
import joblib
import os
#import json

app = Flask(__name__)

# Load the model
model = joblib.load(open('titanic_model.pkl', 'rb')) # rb means read binary

with open(os.path.join(os.path.dirname(__file__), 'titanic_model.pkl'), 'rb') as f:
    model = joblib.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # form for user data
        pclass = int(request.form['pclass'])
        sex= int(request.form['sex'])
        age = float(request.form['age'])    
        sibsp = int(request.form['sibsp'])
        parch = int(request.form['parch'])
        fare = float(request.form['fare'])

        # Create a feature array for prediction
        features = np.array([[pclass,sex,age,sibsp,parch,fare]])

        # Make a prediction using the loaded model
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0][1]  # Probability of survival
        confidence = round(probability* 100,2) # confidence percentage

        #determine the result based on the prediction
        if prediction == 1:
            prediction_text = 'Survived'
            result_class = 'success'

        else:
            prediction_text = 'Did not survive'
            result_class = 'not-survived'

        confidence_text = f'Confidence: {confidence:.2f}%'

        return render_template('index.html', prediction_text=prediction_text, 
                                confidence_text=confidence_text,
                                  result_class=result_class)  
    except Exception as e:
        return render_template('index.html', error_message=str(e))


if __name__ == '__main__':
    app.run(debug=True)
