import streamlit as st
import pandas as pd
import joblib

# =====================
# Load Models
# =====================

model = joblib.load("models/clv_model.pkl")
features = joblib.load("models/features.pkl")
country_encoder = joblib.load("models/country_encoder.pkl")

# =====================
# Page Configuration
# =====================

st.set_page_config(
    page_title="Customer Lifetime Value Prediction",
    page_icon="💰",
    layout="wide"
)

# =====================
# Title
# =====================

st.title("💰 Customer Lifetime Value Prediction & Customer Segmentation Platform")

st.markdown("""
AI-powered customer value estimation and business decision support system for retail businesses.
""")

# =====================
# Sidebar
# =====================

with st.sidebar:

    st.header("📋 System Information")

    st.write("**Model:** Random Forest Regressor")

    st.write("**R² Score:** 0.81")

    st.write("**Domain:** Retail & E-Commerce")

    st.write("### Features Used")

    st.write("""
    • Recency

    • Customer Tenure

    • Unique Orders

    • Total Purchases

    • Average Order Value

    • Purchase Rate

    • Country
    """)

# =====================
# Customer Profile
# =====================

st.subheader("Customer Profile")

col1, col2 = st.columns(2)

with col1:

    country = st.selectbox(
        "Country",
        sorted(country_encoder.classes_)
    )

    customer_tenure = st.number_input(
        "Customer Tenure (Days)",
        min_value=0,
        value=180
    )

with col2:

    recency = st.number_input(
        "Recency (Days Since Last Purchase)",
        min_value=1,
        value=30
    )

# =====================
# Purchase Behavior
# =====================

st.subheader("Purchase Behavior")

col3, col4 = st.columns(2)

with col3:

    unique_orders = st.number_input(
        "Number of Orders",
        min_value=1,
        value=5
    )

    total_purchases = st.number_input(
        "Total Purchases",
        min_value=1,
        value=500
    )

with col4:

    average_order_value = st.number_input(
        "Average Order Value ($)",
        min_value=1.0,
        value=100.0
    )

# =====================
# Predict Button
# =====================

if st.button("Predict CLV", use_container_width=True):

    country_encoded = country_encoder.transform([country])[0]

    purchase_rate = (
        total_purchases /
        (customer_tenure + 1)
    )

    input_data = pd.DataFrame({
        'Recency': [recency],
        'Customer_Tenure': [customer_tenure],
        'Unique_Orders': [unique_orders],
        'Total_Purchases': [total_purchases],
        'Average_Order_Value': [average_order_value],
        'Purchase_Rate': [purchase_rate],
        'Country': [country_encoded]
    })

    prediction = model.predict(input_data)[0]

    # =====================
    # Customer Segmentation
    # =====================

    if prediction < 1000:
        segment = "Low Value Customer"

    elif prediction < 5000:
        segment = "Medium Value Customer"

    elif prediction < 15000:
        segment = "High Value Customer"

    else:
        segment = "VIP Customer"

    # =====================
    # Retention Risk
    # =====================

    if recency > 180:
        retention_risk = "High"

    elif recency > 90:
        retention_risk = "Medium"

    else:
        retention_risk = "Low"

    # =====================
    # Results
    # =====================

    st.success(
        f"💰 Estimated Customer Lifetime Value: ${prediction:,.2f}"
    )

    st.info(
        f"**Customer Segment:** {segment}"
    )

    # =====================
    # Recommendations
    # =====================

    st.subheader("Business Recommendations")

    if segment == "VIP Customer":

        st.success("""
        ✅ Offer Exclusive Loyalty Rewards

        ✅ Early Access to New Products

        ✅ Premium Customer Support

        ✅ Personalized Offers
        """)

    elif segment == "High Value Customer":

        st.success("""
        ✅ Provide Premium Discounts

        ✅ Encourage Repeat Purchases

        ✅ Personalized Marketing

        ✅ Upselling Opportunities
        """)

    elif segment == "Medium Value Customer":

        st.warning("""
        ✅ Run Targeted Marketing Campaigns

        ✅ Offer Discount Coupons

        ✅ Product Recommendations

        ✅ Increase Engagement
        """)

    else:

        st.error("""
        ✅ Re-engagement Campaigns

        ✅ Win-Back Offers

        ✅ Special Promotions

        ✅ Customer Retention Strategies
        """)

    # =====================
    # Business Insights
    # =====================

    st.markdown("## Business Insights")

    metric1, metric2, metric3 = st.columns(3)

    metric1.metric(
        "Predicted CLV",
        f"${prediction:,.0f}"
    )

    metric2.metric(
        "Customer Segment",
        segment
    )

    metric3.metric(
        "Retention Risk",
        retention_risk
    )

    # =====================
    # Customer Profile Summary
    # =====================

    st.markdown("## Customer Summary")

    summary1, summary2, summary3 = st.columns(3)

    summary1.metric(
        "Customer Tenure",
        f"{customer_tenure} Days"
    )

    summary2.metric(
        "Orders",
        unique_orders
    )

    summary3.metric(
        "Purchase Rate",
        f"{purchase_rate:.2f}"
    )