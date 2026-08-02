# ==========================================
# IMPORT LIBRARIES
# ==========================================

import math
from datetime import datetime

# ==========================================
# CALCULATE DISTANCE (KM)
# ==========================================

def haversine_distance(lat1, lon1, lat2, lon2):

    R = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.asin(math.sqrt(a))

    return R * c

# ==========================================
# PEAK HOUR
# ==========================================

def is_peak_hour(hour):

    if (7 <= hour <= 10) or (17 <= hour <= 20):
        return 1

    return 0

# ==========================================
# WEEKEND
# ==========================================

def is_weekend(day):

    if day >= 5:
        return 1

    return 0

# ==========================================
# TRAFFIC SCORE
# ==========================================

def traffic_score(distance, peak):

    score = 1

    if distance > 10:
        score += 1

    if peak == 1:
        score += 1

    return score

# ==========================================
# DATE FEATURES
# ==========================================

def get_date_features():

    now = datetime.now()

    hour = now.hour

    day = now.weekday()

    month = now.month

    weekend = is_weekend(day)

    peak = is_peak_hour(hour)

    return hour, day, month, weekend, peak