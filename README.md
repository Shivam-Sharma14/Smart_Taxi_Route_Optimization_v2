# 🚖 Smart Taxi Route Optimization using Machine Learning

## 🌐 Live Demo

https://smart-taxi-route-optimization-v2.streamlit.app/

---

# 📌 Project Overview

Smart Taxi Route Optimization is a Machine Learning web application that predicts the Estimated Time of Arrival (ETA) for taxi trips using the NYC Taxi Trip Duration dataset.

The project uses an XGBoost Regression model to estimate trip duration based on pickup location, drop location, passenger count, traffic score, and location clusters.

The application also visualizes the taxi route, generates trip analytics, stores trip history, and allows users to download trip reports in PDF format.

---

# ✨ Features

- 🚖 ETA Prediction using XGBoost
- 📍 Pickup & Drop Clustering
- 📏 Distance Calculation
- 🚦 Traffic Score Prediction
- 🛣 Route Quality Analysis
- 🗺 Interactive Route Map
- 📊 Trip Analytics Dashboard
- 📄 PDF Report Generation
- 🕒 Trip History
- 💻 Responsive Streamlit UI

---

# 🧠 Machine Learning Model

### Model Used

- XGBoost Regressor

### Features Used

- Vendor ID
- Passenger Count
- Pickup Hour
- Pickup Day
- Pickup Month
- Distance (KM)
- Traffic Score
- Pickup Cluster
- Drop Cluster
- Weekend Indicator
- Peak Hour Indicator

---

# 🛠 Tech Stack

### Programming Language

- Python

### Machine Learning

- XGBoost
- Scikit-Learn

### Data Processing

- Pandas
- NumPy

### Visualization

- Plotly
- Folium

### Web Framework

- Streamlit

### API

- OpenRouteService API

### Report Generation

- ReportLab PDF

---

# 📂 Project Structure

```
Smart_Taxi_Route_Optimization_v2/

│── app.py
│── predict.py
│── map_utils.py
│── analytics.py
│── history.py
│── pdf_report.py
│── utils.py
│── config.py
│── requirements.txt
│── README.md
│── assets/
│   └── css/
│       └── style.css
│── pickup_cluster.pkl
│── drop_cluster.pkl
│── feature_columns.pkl
│── xgboost_taxi_route_model.json
```

---

# 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/Shivam-Sharma14/Smart_Taxi_Route_Optimization_v2.git
```

### Install Requirements

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

# 📊 Dataset

NYC Taxi Trip Duration Dataset

---

# 🚀 Live Application

https://smart-taxi-route-optimization-v2.streamlit.app/

---

# 📈 Future Improvements

- Live Traffic API Integration
- Weather API Integration
- Taxi Fare Prediction
- Route Recommendation System
- Mobile Responsive UI
- Interactive Dashboard Enhancements

---

# 👨‍💻 Developer

## Shivam Sharma

Machine Learning Enthusiast | Python Developer

### GitHub

https://github.com/Shivam-Sharma14

### LinkedIn

https://www.linkedin.com/in/shivam-sharma-8b03aa299/

---

# ⭐ Support

If you like this project, don't forget to ⭐ star this repository on GitHub.