Smart Inventory Forecasting System
🚀 Overview

Smart Inventory Forecasting System is an AI-powered inventory management application that predicts product demand and recommends optimized inventory orders using Machine Learning.

The project combines:

📊 Machine Learning Forecasting
⚡ FastAPI Backend
🎨 Streamlit Dashboard
🗄️ MySQL Database
🔐 Secure API Authentication
📈 Interactive Analytics

This system helps businesses reduce:

Overstocking
Stock shortages
Inventory waste
Manual forecasting efforts
✨ Features
🔮 AI-Based Demand Prediction
📦 Safety Stock Calculation
🛒 Recommended Inventory Order Quantity
🏪 Store-wise Inventory Analysis
📈 Interactive Dashboard & Charts
🔐 Secure API Key Authentication
🗄️ Database Storage for Predictions
📊 Sales Trend Visualization
🎯 Model Performance Metrics
🌐 REST API Integration
🛠️ Tech Stack
Frontend
Python
Streamlit
Plotly
Backend
FastAPI
Pydantic
Machine Learning
Scikit-learn
Pandas
NumPy
Joblib
Database
MySQL
Security
API Key Authentication
dotenv
📂 Project Structure
inventory_project/
│
├── models/
│   └── inventory_model.pkl
│
├── src/
│   ├── app.py
│   ├── api.py
│   ├── database.py
│   └── requirements.txt
│
├── .env
├── README.md
└── predictions.db
⚙️ Installation
1️⃣ Clone Repository
git clone https://github.com/your-username/smart-inventory-forecasting.git
2️⃣ Navigate to Project
cd smart-inventory-forecasting
3️⃣ Create Virtual Environment
python -m venv venv

Activate environment:

Windows
venv\Scripts\activate
Linux/Mac
source venv/bin/activate
4️⃣ Install Dependencies
pip install -r requirements.txt
🔐 Environment Variables

Create .env file:

INVENTORY_API_KEY=your_secret_api_key
🗄️ Database Setup

Create MySQL database table:

CREATE TABLE predictions (
    id INT PRIMARY KEY AUTO_INCREMENT,
    store_name VARCHAR(255),
    item_name VARCHAR(255),
    predicted_sales FLOAT,
    safety_stock FLOAT,
    total_recommended_order FLOAT,
    prediction_date DATETIME
);
▶️ Run FastAPI Server
uvicorn api:app --reload

API runs on:

http://127.0.0.1:8000
▶️ Run Streamlit Dashboard
streamlit run app.py

Dashboard runs on:

http://localhost:8501
📊 Machine Learning Features

The model uses:

Store Information
Item Information
Historical Sales
Rolling Mean Sales
Lag Features
Seasonal Demand Patterns
📈 Dashboard Preview
Features Available
📦 Inventory Forecasting
📊 Analytics Dashboard
📉 Demand Trends
🎯 Model Accuracy Metrics
🔐 Authentication System
🔮 Prediction Outputs

The system predicts:

Forecasted Demand
Safety Stock
Recommended Order Quantity
🧠 Real-World Use Cases

This project can be used by:

Retail Stores
E-commerce Platforms
Warehouses
Supply Chain Companies
Supermarkets
Electronics Stores
🔐 API Security

The backend API is protected using:

API Key Authentication
Environment Variables
FastAPI Dependency Validation
📌 Future Improvements
Docker Deployment
Cloud Deployment (AWS/Azure)
Real-Time Sales Integration
Multi-User Authentication
Advanced Deep Learning Forecasting
Power BI Integration
Automated Supplier Notifications
👨‍💻 Author
Shubham Bhagile

Aspiring Data Scientist | Machine Learning Enthusiast | Python Developer
