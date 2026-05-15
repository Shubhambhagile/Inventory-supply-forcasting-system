# 📦 Smart Inventory Forecasting System

An AI-powered inventory forecasting and supply chain optimization system built using Machine Learning, FastAPI, Streamlit, and MySQL.

---

# 🚀 Project Overview

This project predicts future product demand and recommends optimal inventory levels using Machine Learning.

The system helps businesses:

* Reduce stock shortages
* Avoid overstocking
* Improve warehouse planning
* Analyze inventory trends
* Automate inventory decisions

---

# 🧠 Features

## ✅ Machine Learning Forecasting

* Predict future product demand
* Analyze historical sales trends
* Generate inventory recommendations

## ✅ Interactive Dashboard

Built with Streamlit:

* KPI metrics
* Charts & analytics
* AI insights
* Prediction visualizations
* Trend analysis

## ✅ Authentication System

* Secure login page
* Session management
* Protected dashboard access

## ✅ FastAPI Backend

* REST API endpoints
* Secure API key authentication
* Real-time prediction service

## ✅ MySQL Database Integration

* Save prediction history
* Store inventory records
* Persistent data management

---

# 🏗️ Tech Stack

| Technology              | Purpose                   |
| ----------------------- | ------------------------- |
| Python                  | Core programming language |
| Streamlit               | Frontend dashboard        |
| FastAPI                 | Backend API               |
| Scikit-learn            | Machine Learning          |
| Pandas                  | Data processing           |
| Plotly                  | Interactive charts        |
| MySQL                   | Database                  |
| Streamlit Authenticator | Login system              |

---

# 📂 Project Structure

```bash
inventory_project/
│
├── models/
│   └── inventory_model.pkl
│
├── src/
│   ├── api.py
│   ├── app.py
│   ├── database.py
│   └── train_model.py
│
├── inventory.db
├── requirements.txt
└── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone <your-github-repo-link>
cd inventory_project
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🛢️ MySQL Setup

## Create Database

```sql
CREATE DATABASE inventory_db;
```

---

## Create Table

```sql
USE inventory_db;

CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    store_id INT,
    item_id INT,
    predicted_sales FLOAT,
    safety_stock FLOAT,
    recommended_order FLOAT,
    prediction_date DATETIME
);
```

---

# 🔐 Environment Variables

Create a `.env` file:

```env
API_KEY=your_secret_key
```

---

# ▶️ Running The Backend

Go to src folder:

```bash
cd src
```

Run FastAPI:

```bash
uvicorn api:app --reload
```

API runs on:

```bash
http://127.0.0.1:8000
```

---

# ▶️ Running The Frontend

Inside src folder:

```bash
streamlit run app.py
```

Frontend runs on:

```bash
http://localhost:8501
```

---

# 🔮 Example Prediction Request

```json
{
  "store": 1,
  "item": 5,
  "month": 6,
  "day_of_week": 2,
  "day_of_year": 120,
  "sales_lag_365": 45,
  "sales_lag_90": 30,
  "rolling_mean_90": 35
}
```

---

# 📊 Model Performance

| Metric   | Score |
| -------- | ----- |
| MAE      | 10    |
| RMSE     | 15    |
| R² Score | 0.89  |

---

# 🌍 Real-World Applications

* Retail inventory forecasting
* Warehouse optimization
* Supply chain analytics
* E-commerce stock prediction
* Manufacturing demand forecasting
* Pharmaceutical inventory planning

---

# 🔥 Future Improvements

* Cloud deployment
* Docker support
* Real-time inventory tracking
* Email alerts
* Admin dashboard
* Supplier management
* Multi-user system
* AI chatbot assistant
* Auto model retraining

---

# 👨‍💻 Author

## Shubham Bhagile

AI & Data Science Enthusiast

---

# ⭐ If You Like This Project

Give it a star on GitHub ⭐
