
import streamlit as st
import requests
import pandas as pd

st.title("SuperKart Sales Prediction")

# Tabs for single and batch inference
tab1, tab2 = st.tabs(["Single Prediction", "Batch Prediction"])

with tab1:
    st.header("Single Product Prediction")

    # Input fields for product and store data
    Product_Weight = st.number_input("Product Weight", min_value=0.0, value=12.66)
    Product_Sugar_Content = st.selectbox("Product Sugar Content", ["Low Sugar", "Regular", "No Sugar"])
    Product_Allocated_Area = st.number_input("Product Allocated Area", min_value=0.0, value=0.056)
    Product_MRP = st.number_input("Product MRP", min_value=0.0, value=142.0)
    Store_Size = st.selectbox("Store Size", ["High", "Medium", "Small"])
    Store_Location_City_Type = st.selectbox("Store Location City Type", ["Tier 1", "Tier 2", "Tier 3"])
    Store_Type = st.selectbox("Store Type", ["Supermarket Type1", "Supermarket Type2", "Departmental Store", "Food Mart"])
    Product_Id2 = st.selectbox("Product Category", ["FD", "NC", "DR"])
    Store_Age_Years = st.number_input("Store Age (Years)", min_value=0, value=17)
    Product_Type_Category = st.selectbox("Product Type Category", ["Perishables", "Non Perishables"])

    product_data = {
        "Product_Weight": Product_Weight,
        "Product_Sugar_Content": Product_Sugar_Content,
        "Product_Allocated_Area": Product_Allocated_Area,
        "Product_MRP": Product_MRP,
        "Store_Size": Store_Size,
        "Store_Location_City_Type": Store_Location_City_Type,
        "Store_Type": Store_Type,
        "Product_Id2": Product_Id2,
        "Store_Age_Years": Store_Age_Years,
        "Product_Type_Category": Product_Type_Category
    }

    if st.button("Predict", type='primary'):
        try:
            response = requests.post(f"{st.session_state.get('api_url', 'http://localhost:7860')}/v1/predict", json=product_data)
            if response.status_code == 200:
                result = response.json()
                predicted_sales = result["Sales"]
                st.success(f"Predicted Product Store Sales Total: ${predicted_sales:,.2f}")
            else:
                st.error(f"Error: {response.text}")
        except Exception as e:
            st.error(f"Could not connect to API: {e}")

with tab2:
    st.header("Batch Prediction")
    st.write("Upload a CSV file with the required columns to get predictions for multiple products.")

    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

    if uploaded_file is not None:
        batch_data = pd.read_csv(uploaded_file)
        st.write("Preview of uploaded data:")
        st.dataframe(batch_data.head())

        if st.button("Run Batch Prediction", type='primary'):
            predictions = []
            progress = st.progress(0)

            for i, row in batch_data.iterrows():
                try:
                    response = requests.post(
                        f"{st.session_state.get('api_url', 'http://localhost:7860')}/v1/predict",
                        json=row.to_dict()
                    )
                    if response.status_code == 200:
                        predictions.append(response.json()["Sales"])
                    else:
                        predictions.append(None)
                except:
                    predictions.append(None)

                progress.progress((i + 1) / len(batch_data))

            batch_data["Predicted_Sales"] = predictions
            st.write("Predictions:")
            st.dataframe(batch_data)

            # Download button for results
            csv = batch_data.to_csv(index=False)
            st.download_button("Download Results", csv, "predictions.csv", "text/csv")

# Sidebar for API configuration
with st.sidebar:
    st.header("API Configuration")
    api_url = st.text_input("Backend API URL", value="http://localhost:7860")
    if st.button("Set API URL"):
        st.session_state['api_url'] = api_url
        st.success(f"API URL set to: {api_url}")
