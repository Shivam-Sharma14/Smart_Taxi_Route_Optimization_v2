# ==========================================
# IMPORT LIBRARIES
# ==========================================

import streamlit as st
import plotly.graph_objects as go


# ==========================================
# SHOW ANALYTICS DASHBOARD
# ==========================================

def show_dashboard(result):

    eta = round(result["predicted_time"] / 60, 2)
    distance = result["distance_km"]
    traffic = result["traffic_score"]

    fig = go.Figure()

    fig.add_trace(
        go.Bar(
            x=["ETA", "Distance", "Traffic"],
            y=[eta, distance, traffic],
            text=[eta, distance, traffic],
            textposition="outside"
        )
    )

    fig.update_layout(

        title="Trip Analytics",

        xaxis_title="Metrics",

        yaxis_title="Values",

        height=450,

        template="plotly_white"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )