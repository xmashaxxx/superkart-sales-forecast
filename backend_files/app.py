
# Import necessary libraries
import numpy as np
import joblib  # For loading the serialized model
import pandas as pd  # For data manipulation
from flask import Flask, request, jsonify  # For creating the Flask API

# Initializing Flask app with a name
superkart_api = Flask("Super-Kart-Mart")

# Loading the trained sales prediction model
model = joblib.load("super_kart_model_v1.joblib")

# Defining a route for the home page
@superkart_api.get('/')
def home():
    return "SuperKart Prediction API is live."


# Defining an endpoint to predict sales for product
@superkart_api.post('/v1/predict')
def predict_sales():
    # Try to read JSON
    try:
        data = request.get_json()
    except:
        return jsonify({"error": "Invalid JSON"}), 400

    # Required fields
    required = [
        'Product_Weight',
        'Product_Sugar_Content',
        'Product_Allocated_Area',
        'Product_MRP',
        'Store_Size',
        'Store_Location_City_Type',
        'Store_Type',
        'Product_Id2',
        'Store_Age_Years',
        'Product_Type_Category'
    ]

    # Check for missing fields
    missing = [col for col in required if col not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {missing}"}), 400

    # Extract fields
    sample = {
        'Product_Weight': data['Product_Weight'],
        'Product_Sugar_Content': data['Product_Sugar_Content'],
        'Product_Allocated_Area': data['Product_Allocated_Area'],
        'Product_MRP': data['Product_MRP'],
        'Store_Size': data['Store_Size'],
        'Store_Location_City_Type': data['Store_Location_City_Type'],
        'Store_Type': data['Store_Type'],
        'Product_Id2': data['Product_Id2'],
        'Store_Age_Years': data['Store_Age_Years'],
        'Product_Type_Category': data['Product_Type_Category']
    }

    # Convert to DataFrame
    input_data = pd.DataFrame([sample])

    # Predict
    prediction = model.predict(input_data).tolist()[0]

    # Return result
    return jsonify({'Sales': prediction})

# Run the Flask app in debug mode
if __name__ == '__main__':
    superkart_api.run(debug=True)
