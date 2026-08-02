# ==========================================
# IMPORT LIBRARIES
# ==========================================

import streamlit as st
import pandas as pd
from datetime import datetime


# ==========================================
# SAVE HISTORY
# ==========================================

def save_history(result):

    if "history" not in st.session_state:

        st.session_state["history"] = []

    st.session_state["history"].append({

        "Time":
        datetime.now().strftime("%d-%m-%Y %H:%M"),

        "ETA (Min)":
        round(result["predicted_time"]/60,2),

        "Distance (KM)":
        result["distance_km"],

        "Traffic":
        result["traffic_score"],

        "Route":
        result["route_quality"]

    })


# ==========================================
# SHOW HISTORY
# ==========================================

def show_history():

    if "history" not in st.session_state:

        return

    st.subheader("📝 Trip History")

    df = pd.DataFrame(
        st.session_state["history"]
    )

    st.dataframe(
        df,
        use_container_width=True
    )