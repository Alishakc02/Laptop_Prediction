
import streamlit as st
import pickle
import numpy as np


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="Laptop Price Predictor",
    page_icon="💻",
    layout="centered"
)


# =========================================================
# CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #f5f4f0;
}

.block-container {
    max-width: 900px;
    padding-top: 2.5rem;
    padding-bottom: 2rem;
}


/* ---------------- TITLE ---------------- */

h1 {
    text-align: center;
    color: #242424 !important;
    font-size: 2.5rem !important;
    margin-bottom: 5px !important;
}

.subtitle {
    text-align: center;
    color: #77736d;
    margin-bottom: 1.5rem;
}


/* ---------------- SECTION ---------------- */

.section-title {
    color: #30302d;
    font-size: 1.15rem;
    font-weight: 600;
    border-bottom: 1px solid #d9d7d1;
    padding-bottom: 8px;
    margin-top: 22px;
    margin-bottom: 14px;
}


/* ---------------- INPUTS ---------------- */

label {
    color: #45433f !important;
}


/* ---------------- BUTTON ---------------- */

.stButton {
    margin-top: 20px;
}

.stButton > button {
    width: 100%;
    background-color: #2f5d50;
    color: white;
    border: none;
    border-radius: 8px;
    height: 50px;
    font-size: 16px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #254b40;
    color: white;
}


/* ---------------- RESULT ---------------- */

.price-container {
    text-align: center;
    background-color: #ebe9e2;
    border: 1px solid #d7d4cb;
    border-radius: 12px;
    padding: 22px;
    margin-top: 12px;
}

.price-label {
    color: #77736d;
    font-size: 16px;
    margin-bottom: 5px;
}

.price-value {
    color: #2f5d50;
    font-size: 38px;
    font-weight: bold;
}


/* ---------------- FOOTER ---------------- */

.footer {
    text-align: center;
    color: #99958d;
    font-size: 13px;
    margin-top: 25px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# LOAD MODEL
# =========================================================

@st.cache_resource
def load_model():
    with open("pipe.pkl", "rb") as file:
        return pickle.load(file)


@st.cache_data
def load_data():
    with open("df.pkl", "rb") as file:
        return pickle.load(file)


pipe = load_model()
df = load_data()


# =========================================================
# TITLE
# =========================================================

st.title("💻 Laptop Price Predictor")

st.markdown(
    '<div class="subtitle">'
    'Estimate the price of a laptop from its specifications.'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# BASIC SPECIFICATIONS
# =========================================================

st.markdown(
    '<div class="section-title">Basic Specifications</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    company = st.selectbox(
        "Brand",
        df["Company"].unique()
    )

with col2:
    type_name = st.selectbox(
        "Laptop Type",
        df["TypeName"].unique()
    )


col1, col2 = st.columns(2)

with col1:
    ram = st.selectbox(
        "RAM (GB)",
        [2, 4, 6, 8, 12, 16, 24, 32, 64],
        index=3
    )

with col2:
    weight = st.number_input(
        "Weight (kg)",
        min_value=0.5,
        max_value=5.0,
        value=1.5,
        step=0.1
    )


# =========================================================
# DISPLAY
# =========================================================

st.markdown(
    '<div class="section-title">Display</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    touchscreen = st.selectbox(
        "Touchscreen",
        ["No", "Yes"]
    )

with col2:
    ips = st.selectbox(
        "IPS Panel",
        ["No", "Yes"]
    )


col1, col2 = st.columns(2)

with col1:
    screen_size = st.slider(
        "Screen Size (inches)",
        10.0,
        18.0,
        15.5,
        0.1
    )

with col2:
    resolution = st.selectbox(
        "Screen Resolution",
        [
            "1920x1080",
            "1366x768",
            "1600x900",
            "3840x2160",
            "3200x1800",
            "2880x1800",
            "2560x1600",
            "2560x1440",
            "2304x1440"
        ]
    )


# =========================================================
# PERFORMANCE
# =========================================================

st.markdown(
    '<div class="section-title">Performance</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    cpu = st.selectbox(
        "CPU Brand",
        df["Cpu brand"].unique()
    )

with col2:
    gpu = st.selectbox(
        "GPU Brand",
        df["Gpu brand"].unique()
    )


# =========================================================
# STORAGE
# =========================================================

st.markdown(
    '<div class="section-title">Storage</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    hdd = st.selectbox(
        "HDD (GB)",
        [0, 128, 256, 512, 1024, 2048]
    )

with col2:
    ssd = st.selectbox(
        "SSD (GB)",
        [0, 8, 128, 256, 512, 1024]
    )


# =========================================================
# OPERATING SYSTEM
# =========================================================

st.markdown(
    '<div class="section-title">Operating System</div>',
    unsafe_allow_html=True
)

os = st.selectbox(
    "Operating System",
    df["os"].unique()
)


# =========================================================
# PREDICT BUTTON
# =========================================================

predict = st.button("Predict Price")


# =========================================================
# PREDICTION
# =========================================================

if predict:

    # Convert Yes / No to 1 / 0
    touchscreen_val = 1 if touchscreen == "Yes" else 0
    ips_val = 1 if ips == "Yes" else 0

    # Extract Resolution
    X_res = int(resolution.split("x")[0])
    Y_res = int(resolution.split("x")[1])

    # Calculate PPI
    ppi = ((X_res ** 2) + (Y_res ** 2)) ** 0.5 / screen_size

    # Create Query
    query = np.array([
        company,          # Company
        type_name,        # TypeName
        screen_size,      # Inches
        ram,              # Ram
        weight,           # Weight
        touchscreen_val,  # Touchscreen
        ips_val,          # Ips
        X_res,            # X_res
        Y_res,            # Y_res
        ppi,              # ppi
        cpu,              # Cpu brand
        hdd,              # HDD
        ssd,              # SSD
        gpu,              # Gpu brand
        os                # os
    ], dtype=object).reshape(1, 15)

    # Predict
    try:
        prediction = pipe.predict(query)[0]
        price = int(np.exp(prediction))

        # Clean result (only estimated price, no visible tags)
        st.markdown(
            f"""
            <div class="price-container">
                <div class="price-label">Estimated Price</div>
                <div class="price-value">NPR {price:,.0f}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    except Exception as e:
        st.error("Prediction failed.")
        st.write(e)


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    '<div class="footer">'
    'Laptop Price Predictor · Machine Learning Project'
    '</div>',
    unsafe_allow_html=True
)
