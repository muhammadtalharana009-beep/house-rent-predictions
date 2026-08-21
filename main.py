<<<<<<< HEAD
import os

import joblib
import pandas as pd
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="House Rent Prediction",
    page_icon="🏠",
    layout="centered"
)
st.title("🏠 House Rent Prediction")
st.write("Enter the property details to predict the monthly rent.")

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'house_rent_model.pkl')
ENCODERS_PATH = os.path.join(os.path.dirname(__file__), 'house_rent_encoders.pkl')
FEATURE_ORDER_PATH = os.path.join(os.path.dirname(__file__), 'house_rent_feature_order.pkl')
CITY_LOCALITIES_PATH = os.path.join(os.path.dirname(__file__), 'house_rent_city_localities.pkl')


@st.cache_resource
def load_artifacts():
    model = joblib.load(MODEL_PATH)
    encoders = joblib.load(ENCODERS_PATH)
    feature_order = joblib.load(FEATURE_ORDER_PATH)
    city_localities = joblib.load(CITY_LOCALITIES_PATH)
    return model, encoders, feature_order, city_localities


model, encoders, feature_order, city_localities = load_artifacts()

# BHK and Bathroom are dropdowns of the exact values seen in training, not free numeric
# entry - e.g. Bathroom never saw 8 or 9 in training, so those shouldn't be offered as
# if the model had learned anything about them.

# --- Property basics ---
bhk = st.selectbox(
    label="Select BHK (bedrooms):",
    options=[1, 2, 3, 4, 5, 6],
    index=None,
    placeholder="Select number of bedrooms"
)

size = st.number_input(
    label="Enter Size (sq. ft.):",
    min_value=10,
    max_value=8000,
    step=1,
    value=None,
    placeholder="e.g., 900 sq. ft."
)

bathroom = st.selectbox(
    label="Select number of Bathrooms:",
    options=[1, 2, 3, 4, 5, 6, 7, 10],
    index=None,
    placeholder="Select number of bathrooms"
)

floor = st.selectbox(
    label="Select Floor:",
    options=encoders['Floor'].classes_,
    index=None,
    placeholder="e.g., 2 out of 4"
)

area_type = st.selectbox(
    label="Select Area Type:",
    options=encoders['Area Type'].classes_,
    index=None,
    placeholder="Select an area type"
)

furnishing_status = st.selectbox(
    label="Select Furnishing Status:",
    options=encoders['Furnishing Status'].classes_,
    index=None,
    placeholder="Select furnishing status"
)

tenant_preferred = st.selectbox(
    label="Select Tenant Preferred:",
    options=encoders['Tenant Preferred'].classes_,
    index=None,
    placeholder="Select tenant preference"
)

point_of_contact = st.selectbox(
    label="Select Point of Contact:",
    options=encoders['Point of Contact'].classes_,
    index=None,
    placeholder="Select point of contact"
)

# --- City first, then Area Locality filtered to that city ---
# Area Locality's options depend on which City is picked, so City must be selected
# first - otherwise a user could pick a locality that doesn't actually exist in the
# chosen city (e.g. a Bangalore locality while City = Mumbai), which the model would
# happily "predict" on even though that address is meaningless.
city = st.selectbox(
    label="Select City:",
    options=encoders['City'].classes_,
    index=None,
    placeholder="Select a city"
)

if city:
    area_locality = st.selectbox(
        label="Select Area Locality:",
        options=city_localities[city],
        index=None,
        placeholder=f"Start typing to search a locality in {city}"
    )
else:
    area_locality = None
    st.selectbox(
        label="Select Area Locality:",
        options=[],
        index=None,
        placeholder="Select a City first",
        disabled=True
    )

if st.button('Predict'):
    values = [bhk, size, floor, area_type, area_locality,
              city, furnishing_status, tenant_preferred, bathroom, point_of_contact]

    if any(v is None for v in values):
        st.warning("Please fill in all fields before predicting.")
    else:
        # Each dropdown value goes through the LabelEncoder that was fit on that
        # specific column during training, matching training-time codes exactly.
        input_row = {
            'BHK': bhk,
            'Size': size,
            'Floor': encoders['Floor'].transform([floor])[0],
            'Area Type': encoders['Area Type'].transform([area_type])[0],
            'Area Locality': encoders['Area Locality'].transform([area_locality])[0],
            'City': encoders['City'].transform([city])[0],
            'Furnishing Status': encoders['Furnishing Status'].transform([furnishing_status])[0],
            'Tenant Preferred': encoders['Tenant Preferred'].transform([tenant_preferred])[0],
            'Bathroom': bathroom,
            'Point of Contact': encoders['Point of Contact'].transform([point_of_contact])[0],
        }

        input_data = pd.DataFrame([input_row])[feature_order]
        pred = model.predict(input_data)[0]

        st.success(f"Predicted Monthly Rent: ₹{pred:,.0f}")
=======
import os

import joblib
import pandas as pd
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="House Rent Prediction",
    page_icon="🏠",
    layout="centered"
)
st.title("🏠 House Rent Prediction")
st.write("Enter the property details to predict the monthly rent.")

MODEL_PATH = os.path.join(os.path.dirname(__file__), 'house_rent_model.pkl')
ENCODERS_PATH = os.path.join(os.path.dirname(__file__), 'house_rent_encoders.pkl')
FEATURE_ORDER_PATH = os.path.join(os.path.dirname(__file__), 'house_rent_feature_order.pkl')
CITY_LOCALITIES_PATH = os.path.join(os.path.dirname(__file__), 'house_rent_city_localities.pkl')


@st.cache_resource
def load_artifacts():
    model = joblib.load(MODEL_PATH)
    encoders = joblib.load(ENCODERS_PATH)
    feature_order = joblib.load(FEATURE_ORDER_PATH)
    city_localities = joblib.load(CITY_LOCALITIES_PATH)
    return model, encoders, feature_order, city_localities


model, encoders, feature_order, city_localities = load_artifacts()

# BHK and Bathroom are dropdowns of the exact values seen in training, not free numeric
# entry - e.g. Bathroom never saw 8 or 9 in training, so those shouldn't be offered as
# if the model had learned anything about them.

# --- Property basics ---
bhk = st.selectbox(
    label="Select BHK (bedrooms):",
    options=[1, 2, 3, 4, 5, 6],
    index=None,
    placeholder="Select number of bedrooms"
)

size = st.number_input(
    label="Enter Size (sq. ft.):",
    min_value=10,
    max_value=8000,
    step=1,
    value=None,
    placeholder="e.g., 900 sq. ft."
)

bathroom = st.selectbox(
    label="Select number of Bathrooms:",
    options=[1, 2, 3, 4, 5, 6, 7, 10],
    index=None,
    placeholder="Select number of bathrooms"
)

floor = st.selectbox(
    label="Select Floor:",
    options=encoders['Floor'].classes_,
    index=None,
    placeholder="e.g., 2 out of 4"
)

area_type = st.selectbox(
    label="Select Area Type:",
    options=encoders['Area Type'].classes_,
    index=None,
    placeholder="Select an area type"
)

furnishing_status = st.selectbox(
    label="Select Furnishing Status:",
    options=encoders['Furnishing Status'].classes_,
    index=None,
    placeholder="Select furnishing status"
)

tenant_preferred = st.selectbox(
    label="Select Tenant Preferred:",
    options=encoders['Tenant Preferred'].classes_,
    index=None,
    placeholder="Select tenant preference"
)

point_of_contact = st.selectbox(
    label="Select Point of Contact:",
    options=encoders['Point of Contact'].classes_,
    index=None,
    placeholder="Select point of contact"
)

# --- City first, then Area Locality filtered to that city ---
# Area Locality's options depend on which City is picked, so City must be selected
# first - otherwise a user could pick a locality that doesn't actually exist in the
# chosen city (e.g. a Bangalore locality while City = Mumbai), which the model would
# happily "predict" on even though that address is meaningless.
city = st.selectbox(
    label="Select City:",
    options=encoders['City'].classes_,
    index=None,
    placeholder="Select a city"
)

if city:
    area_locality = st.selectbox(
        label="Select Area Locality:",
        options=city_localities[city],
        index=None,
        placeholder=f"Start typing to search a locality in {city}"
    )
else:
    area_locality = None
    st.selectbox(
        label="Select Area Locality:",
        options=[],
        index=None,
        placeholder="Select a City first",
        disabled=True
    )

if st.button('Predict'):
    values = [bhk, size, floor, area_type, area_locality,
              city, furnishing_status, tenant_preferred, bathroom, point_of_contact]

    if any(v is None for v in values):
        st.warning("Please fill in all fields before predicting.")
    else:
        # Each dropdown value goes through the LabelEncoder that was fit on that
        # specific column during training, matching training-time codes exactly.
        input_row = {
            'BHK': bhk,
            'Size': size,
            'Floor': encoders['Floor'].transform([floor])[0],
            'Area Type': encoders['Area Type'].transform([area_type])[0],
            'Area Locality': encoders['Area Locality'].transform([area_locality])[0],
            'City': encoders['City'].transform([city])[0],
            'Furnishing Status': encoders['Furnishing Status'].transform([furnishing_status])[0],
            'Tenant Preferred': encoders['Tenant Preferred'].transform([tenant_preferred])[0],
            'Bathroom': bathroom,
            'Point of Contact': encoders['Point of Contact'].transform([point_of_contact])[0],
        }

        input_data = pd.DataFrame([input_row])[feature_order]
        pred = model.predict(input_data)[0]

        st.success(f"Predicted Monthly Rent: ₹{pred:,.0f}")
>>>>>>> e0c0743 (Intial Commit)
