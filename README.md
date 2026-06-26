# Customer Lifetime Value (CLV) Prediction System

A Machine Learning-based Customer Lifetime Value (CLV) Prediction System that helps retail businesses estimate the future value of customers, classify them into meaningful customer segments, and generate business recommendations to improve customer retention and profitability.

---

## Project Overview

Customer Lifetime Value (CLV) represents the total revenue a business can expect from a customer throughout their relationship.

This project predicts the estimated CLV of a customer using historical purchasing behaviour and automatically categorizes customers into value-based segments. It also provides actionable business recommendations based on the predicted customer segment.

---

## Features

* Predicts Customer Lifetime Value (CLV)
* Customer Segmentation

  * Low Value Customer
  * Medium Value Customer
  * High Value Customer
  * VIP Customer
* Retention Risk Analysis
* Personalized Business Recommendations
* Interactive Streamlit Web Application
* Real-time ML Predictions

---

## Technologies Used

* Python
* Streamlit
* Pandas
* Scikit-learn
* Joblib
* Jupyter Notebook
* VS Code

---

## Machine Learning Model

* **Algorithm:** Random Forest Regressor
* **Model Performance (R² Score):** **0.81**

---

## Input Features

The model predicts CLV using:

* Country
* Customer Tenure
* Recency
* Number of Orders
* Total Purchases
* Average Order Value
* Purchase Rate

---

## Business Outputs

The system provides:

* Estimated Customer Lifetime Value
* Customer Segment
* Retention Risk
* Business Recommendations
* Customer Summary Dashboard

---

## Project Structure

```text
CLV_Prediction_System/
│
├── app.py
├── requirements.txt
├── data/
│   └── OnlineRetail.csv
├── models/
│   ├── clv_model.pkl
│   ├── country_encoder.pkl
│   └── features.pkl
└── notebooks/
    └── CLV_Analysis.ipynb
```

---

## How to Run

Clone the repository

```bash
git clone https://github.com/nanditha4040/CLV_Prediction_System.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## Future Enhancements

* Customer churn prediction
* Marketing campaign recommendations
* Interactive analytics dashboard
* Real-time database integration
* Advanced ensemble models

---

## Team

**Group 4**

* Nanditha M Menon
* Team Members

Chinmaya Vishwa Vidyapeeth
