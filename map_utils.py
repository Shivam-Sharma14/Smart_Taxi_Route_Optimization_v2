# ==========================================
# IMPORT LIBRARIES
# ==========================================

import folium
import openrouteservice

from streamlit_folium import st_folium

from config import ORS_API_KEY

# ==========================================
# SHOW MAP
# ==========================================

def show_map(pickup_lat, pickup_lon, drop_lat, drop_lon):

    # --------------------------------------
    # OpenRouteService Client
    # --------------------------------------

    client = openrouteservice.Client(
        key=ORS_API_KEY
    )

    # --------------------------------------
    # Center Map
    # --------------------------------------

    center_lat = (pickup_lat + drop_lat) / 2
    center_lon = (pickup_lon + drop_lon) / 2

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=11,
        control_scale=True
    )

    # --------------------------------------
    # Pickup Marker
    # --------------------------------------

    folium.Marker(
        location=[pickup_lat, pickup_lon],
        popup="Pickup Location",
        tooltip="Pickup",
        icon=folium.Icon(
            color="green",
            icon="play"
        )
    ).add_to(m)

    # --------------------------------------
    # Drop Marker
    # --------------------------------------

    folium.Marker(
        location=[drop_lat, drop_lon],
        popup="Drop Location",
        tooltip="Drop",
        icon=folium.Icon(
            color="red",
            icon="stop"
        )
    ).add_to(m)

    # --------------------------------------
    # GET REAL ROAD ROUTE
    # --------------------------------------

    try:

        coordinates = [
            (pickup_lon, pickup_lat),
            (drop_lon, drop_lat)
        ]

        route = client.directions(
            coordinates=coordinates,
            profile="driving-car",
            format="geojson"
        )

        route_coordinates = route["features"][0]["geometry"]["coordinates"]

        route_points = [
            [lat, lon]
            for lon, lat in route_coordinates
        ]

        folium.PolyLine(
            route_points,
            color="blue",
            weight=6,
            opacity=0.8
        ).add_to(m)

    except Exception as e:

        print("ORS ERROR:", e)

        folium.PolyLine(
            [
                [pickup_lat, pickup_lon],
                [drop_lat, drop_lon]
            ],
            color="blue",
            weight=5,
            opacity=0.8
        ).add_to(m)

    # --------------------------------------
    # Auto Zoom
    # --------------------------------------

    m.fit_bounds([
        [pickup_lat, pickup_lon],
        [drop_lat, drop_lon]
    ])

    # --------------------------------------
    # Display Map
    # --------------------------------------

    st_folium(
        m,
        use_container_width=True,
        height=500,
        returned_objects=[]
    )