import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt

# Load trained model
model = joblib.load("model.pkl")

st.set_page_config(
    page_title="Savings Prediction",
    page_icon="💰",
    layout="centered"
)

st.title("💰 Desired Savings Prediction")

st.write("Enter Customer Details")

income = st.number_input("Income", min_value=0.0)

desired_percentage = st.number_input(
    "Desired Savings Percentage",
    min_value=0.0,
    max_value=100.0
)

disposable_income = st.number_input(
    "Disposable Income",
    min_value=0.0
)

transport = st.number_input(
    "Transport Expense",
    min_value=0.0
)

healthcare = st.number_input(
    "Healthcare Expense",
    min_value=0.0
)

utilities = st.number_input(
    "Utilities Expense",
    min_value=0.0
)

rent = st.number_input(
    "Rent",
    min_value=0.0
)

groceries = st.number_input(
    "Groceries",
    min_value=0.0
)

if st.button("Predict Savings"):

    input_data = pd.DataFrame({
        "Income":[income],
        "Desired_Savings_Percentage":[desired_percentage],
        "Disposable_Income":[disposable_income],
        "Transport":[transport],
        "Healthcare":[healthcare],
        "Utilities":[utilities],
        "Rent":[rent],
        "Groceries":[groceries]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted Savings : ₹ {prediction[0]:,.2f}")
    saving = prediction[0]

    if saving < 5000:

        st.error("⚠ Low Savings")

        st.write("""
### Recommendation

✔ Build Emergency Fund

✔ Fixed Deposit

✔ Savings Account

Risk : Low
""")

    elif saving < 20000:

        st.warning("🟡 Moderate Savings")

        st.write("""
### Recommendation

✔ SIP

✔ Mutual Fund

✔ Gold ETF

Risk : Medium
""")

    else:

        st.success("🟢 Excellent Savings")

        st.write("""
### Recommendation

✔ Index Fund

✔ Mutual Fund

✔ Stocks

✔ NPS

Risk : High
""")

    # ===============================
    # Financial Health Score
    # ===============================

    score = (saving / income) * 100 if income > 0 else 0

    st.metric(
        "Financial Health Score",
        f"{score:.2f}%"
    )

    # ===============================
    # Pie Chart
    # ===============================

    labels = ["Expenses", "Savings"]

    values = [
        income - saving,
        saving
    ]

    fig, ax = plt.subplots()

    ax.pie(
        values,
        labels=labels,
        autopct="%1.1f%%"
    )

    st.pyplot(fig)




# run code
# open powershell
# cd "C:\Users\Alok Kumar\OneDrive\Desktop"
# dir
#  cd "AI_Personal_Finance_Advisor"
# dir
# cd notebooks
# dir
# streamlit run app.py