# ==========================================
# IMPORT LIBRARIES
# ==========================================

import joblib
import pandas as pd
from xgboost import XGBRegressor

from utils import (
    haversine_distance,
    get_date_features,
    traffic_score
)

from config import (
    MODEL_PATH,
    PICKUP_CLUSTER_PATH,
    DROP_CLUSTER_PATH,
    FEATURE_COLUMNS_PATH
)

# ==========================================
# LOAD MODEL
# ==========================================

xgb_model = XGBRegressor()
xgb_model.load_model(MODEL_PATH)

# ==========================================
# LOAD KMEANS MODELS
# ==========================================

pickup_cluster_model = joblib.load(PICKUP_CLUSTER_PATH)
drop_cluster_model = joblib.load(DROP_CLUSTER_PATH)

# ==========================================
# LOAD FEATURE LIST
# ==========================================

feature_columns = joblib.load(FEATURE_COLUMNS_PATH)

# ==========================================
# PREDICTION FUNCTION
# ==========================================

def predict_eta(
    pickup_lat,
    pickup_lon,
    drop_lat,
    drop_lon,
    passenger_count,
    vendor_id
):

    # --------------------------------------
    # Distance
    # --------------------------------------

    distance = haversine_distance(
        pickup_lat,
        pickup_lon,
        drop_lat,
        drop_lon
    )

    # --------------------------------------
    # Date Features
    # --------------------------------------

    pickup_hour, pickup_day, pickup_month, weekend, peak_hour = get_date_features()

    # --------------------------------------
    # Traffic Score
    # --------------------------------------

    traffic = traffic_score(distance, peak_hour)

    # --------------------------------------
    # Pickup Cluster
    # --------------------------------------

    pickup_cluster = pickup_cluster_model.predict(
        [[pickup_lat, pickup_lon]]
    )[0]

    # --------------------------------------
    # Drop Cluster
    # --------------------------------------

    drop_cluster = drop_cluster_model.predict(
        [[drop_lat, drop_lon]]
    )[0]

    # --------------------------------------
    # Create Input Data
    # --------------------------------------

    input_df = pd.DataFrame([{
        "vendor_id": vendor_id,
        "passenger_count": passenger_count,
        "pickup_hour": pickup_hour,
        "pickup_day": pickup_day,
        "pickup_month": pickup_month,
        "is_weekend": weekend,
        "is_peak_hour": peak_hour,
        "traffic_score": traffic,
        "distance_km": distance,
        "pickup_cluster": pickup_cluster,
        "drop_cluster": drop_cluster
    }])

    # --------------------------------------
    # Arrange Columns
    # --------------------------------------

    input_df = input_df[feature_columns]

    # --------------------------------------
    # Prediction
    # --------------------------------------

    prediction = float(xgb_model.predict(input_df)[0])
    prediction = max(float(prediction), 60)

    # --------------------------------------
    # Route Quality
    # --------------------------------------

    if traffic == 1:
        quality = "Excellent"

    elif traffic == 2:
        quality = "Good"

    else:
        quality = "Heavy Traffic"

    # --------------------------------------
    # Return Result
    # --------------------------------------

    return {

        "predicted_time": round(prediction, 2),

        "distance_km": round(distance, 2),

        "traffic_score": traffic,

        "pickup_cluster": int(pickup_cluster),

        "drop_cluster": int(drop_cluster),

        "route_quality": quality

    }