import streamlit as st
import pickle

# Load model
model = pickle.load(open('Car_Price.pkl','rb'))

st.title("🚗 Car Price Prediction")

# ------------------ BRAND ------------------
brands = ['BMW','Audi','Toyota','Honda','Hyundai']
brand_name = st.selectbox("Brand", brands)
brand_name_enc = {b:i for i,b in enumerate(brands)}[brand_name]

# ------------------ MODEL ------------------
model_list = ['S-Class','Opt','20d','GTX','TSI','Sportz']
model_name = st.selectbox("Model Name", model_list)
model_name_enc = {m:i for i,m in enumerate(model_list)}[model_name]

# ------------------ YEAR ------------------
manufacturing_year = st.number_input("Manufacturing Year", 2000, 2026, 2020)
car_age = 2026 - manufacturing_year

# ------------------ INSURANCE ------------------
insurance_options = [
    'Comprehensive','Zero Dep',
    'Third Party','Not Available'
]
insurance = st.selectbox("Insurance Validity", insurance_options)
insurance_validity_enc = {v:i for i,v in enumerate(insurance_options)}[insurance]

# ------------------ FUEL ------------------
fuel_type_enc = {
    'Petrol':0,
    'Diesel':1,
    'CNG':2
}[st.selectbox("Fuel Type", ['Petrol','Diesel','CNG'])]

# ------------------ SEATS ------------------
seats = st.selectbox("Seats", list(range(2,11)))

# ------------------ KM DRIVEN ------------------
kms_driven = st.number_input("Kilometers Driven", 0, 300000, 50000)
km_per_year = kms_driven / car_age if car_age > 0 else kms_driven

# ------------------ OWNERSHIP ------------------
ownership_enc = {
    'First Owner':0,
    'Second Owner':1,
    'Third Owner':2,
    'Fourth Owner':3,
    'Fifth Owner':4
}[st.selectbox("Ownership", [
    'First Owner','Second Owner','Third Owner','Fourth Owner','Fifth Owner'
])]

# ------------------ TRANSMISSION ------------------
transmission_enc = {
    'Automatic':0,
    'Manual':1
}[st.selectbox("Transmission", ['Automatic','Manual'])]

# ------------------ EXTRA FEATURES ------------------
mileage = st.number_input("Mileage (kmpl)", 5.0, 40.0, 18.0)
engine_cc = st.number_input("Engine (cc)", 800, 5000, 1200)
max_power = st.number_input("Max Power (bhp)", 40.0, 500.0, 100.0)
torque = st.number_input("Torque (Nm)", 50, 1000, 200)

# ------------------ PREDICT ------------------
if st.button("Predict Price 💰"):

    input_data = [[
        brand_name_enc,
        model_name_enc,
        car_age,
        insurance_validity_enc,
        fuel_type_enc,
        seats,
        km_per_year,
        ownership_enc,
        transmission_enc,
        manufacturing_year,   # ✅ IMPORTANT (14th feature)
        mileage,
        engine_cc,
        max_power,
        torque
    ]]

    prediction = model.predict(input_data)

    st.success(f"🚗 Estimated Price: ₹ {round(prediction[0],2)} Lakhs")