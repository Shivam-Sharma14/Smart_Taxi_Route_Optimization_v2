# ==========================================
# IMPORT LIBRARIES
# ==========================================
from history import save_history
from history import show_history
from pdf_report import create_pdf
from analytics import show_dashboard
import streamlit as st
from predict import predict_eta
from map_utils import show_map
import os

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Smart Taxi Route Optimization",
    page_icon="🚖",
    layout="wide"
)
# ==========================================
# LOAD CSS
# ==========================================

def load_css():
    css_path = os.path.join("assets", "css", "style.css")

    if os.path.exists(css_path):
        with open(css_path) as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )

load_css()
# ==========================================
# HEADER
# ==========================================

st.markdown("""
<div style="text-align:center;padding:20px;background:#1E3A8A;border-radius:15px;color:white;">

<h1>🚖 Smart Taxi Route Optimization</h1>

<h3>Machine Learning Based ETA Prediction using XGBoost</h3>

<p>
Predict taxi trip duration, visualize routes, analyze traffic, and generate trip reports.
</p>

</div>
""", unsafe_allow_html=True
)

st.divider()

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🚖 Navigation")
st.sidebar.markdown("---")

st.sidebar.info("""
### Smart Taxi Route Optimization

✔ ETA Prediction

✔ Route Visualization

✔ Trip Analytics

✔ PDF Report

✔ Trip History
""")

page = st.sidebar.radio(
    "Select Page",
    [
        "Prediction",
        "About"
    ]
)
# ==========================================
# PREDICTION PAGE
# ==========================================

if page == "Prediction":

    st.subheader("📍 Enter Pickup & Drop Location")

    col1, col2 = st.columns(2)

    with col1:

        pickup_lat = st.number_input(
            "Pickup Latitude",
            value=40.7580,
            format="%.6f"
        )

        pickup_lon = st.number_input(
            "Pickup Longitude",
            value=-73.9855,
            format="%.6f"
        )

        passenger_count = st.number_input(
            "Passenger Count",
            min_value=1,
            max_value=6,
            value=1
        )

    with col2:

        drop_lat = st.number_input(
            "Drop Latitude",
            value=40.6413,
            format="%.6f"
        )

        drop_lon = st.number_input(
            "Drop Longitude",
            value=-73.7781,
            format="%.6f"
        )

        vendor_id = st.selectbox(
            "Vendor ID",
            [1, 2]
        )

    st.divider()

    if st.button("🚖 Predict Route"):

        with st.spinner("🚖 Calculating Best Route..."):

            st.session_state["result"] = predict_eta(
                pickup_lat,
                pickup_lon,
                drop_lat,
                drop_lon,
                passenger_count,
                vendor_id
            )

# =====================================================
# SHOW RESULT AFTER BUTTON CLICK
# =====================================================

    if "result" in st.session_state:

        result = st.session_state["result"]
        
        save_history(result)

        st.success("✅ ETA Prediction Generated Successfully!")

        st.divider()

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "⏱ ETA",
                f"{result['predicted_time']/60:.2f} Min"
            )

            st.metric(
                "📏 Distance",
                f"{result['distance_km']} KM"
            )

        with col2:

            st.metric(
                "🚦 Traffic",
                result["traffic_score"]
            )

            st.metric(
                "🟢 Route Quality",
                result["route_quality"]
            )

        with col3:

            st.metric(
                "📍 Pickup Cluster",
                result["pickup_cluster"]
            )

            st.metric(
                "📍 Drop Cluster",
                result["drop_cluster"]
            )

        st.divider()

        st.subheader("🗺 Route Map")

        show_map(
            pickup_lat,
            pickup_lon,
            drop_lat,
            drop_lon
        )
        st.divider()

        st.subheader("📊 Trip Analytics")

        show_dashboard(result)
        
# ==========================
# PDF DOWNLOAD
# ==========================
        
        st.divider()

        pdf_file = create_pdf(result)

        with open(pdf_file, "rb") as f:

            st.download_button(

                label="📄 Download Trip Report",

                data=f,

                file_name="Trip_Report.pdf",

                mime="application/pdf"

            )
        st.divider()

        show_history()
# ==========================================
# ABOUT PAGE
# ==========================================

if page == "About":

    st.header("🚖 About Smart Taxi Route Optimization")

    st.markdown("""
    ## 📌 Project Overview

    Smart Taxi Route Optimization is an end-to-end Machine Learning web application that predicts the Estimated Time of Arrival (ETA) for taxi trips.

    The application uses an XGBoost Regression model trained on the NYC Taxi Trip Duration dataset.

    ---

    ## 🚀 Features

    - ETA Prediction
    - Interactive Route Map
    - Traffic Score
    - Route Quality
    - Trip Analytics Dashboard
    - PDF Report Generation
    - Trip History

    ---

    ## 🛠 Tech Stack

    - Python
    - Streamlit
    - XGBoost
    - Scikit-Learn
    - Pandas
    - NumPy
    - Plotly
    - Folium
    - OpenRouteService

    ---

    ## 👨‍💻 Developer

    **Shivam Sharma**

    Machine Learning Enthusiast | Python Developer
    """)
    
    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("ML Model", "XGBoost")

    with col2:
        st.metric("Deployment", "Streamlit Cloud")

    with col3:
        st.metric("Status", "Live ✅")

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray; font-size:15px;">
        🚖 Smart Taxi Route Optimization <br>
        Developed using Python • Streamlit • XGBoost • Machine Learning
    </div>
    """,
    unsafe_allow_html=True
)