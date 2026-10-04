# 💰 AI Personal Finance Advisor
**Project Link:** https://machinelearningproject-umxsxis2dq5v3qczhgkvnm.streamlit.app/

An **Machine Learning-based Personal Finance Advisor** that predicts a customer's desired savings amount based on income, expenses, and desired savings percentage.

The application provides a simple **Streamlit web interface** where users can enter their financial details and receive a predicted savings amount along with a financial health score, savings category, investment recommendations, and an expense-vs-savings visualization.

---

## 🚀 Project Overview

Managing personal finances can be difficult when there are multiple expenses and savings goals.

This project uses a trained **Machine Learning regression model** to predict the expected savings amount based on financial information such as:

* Income
* Desired Savings Percentage
* Disposable Income
* Transport Expenses
* Healthcare Expenses
* Utilities
* Rent
* Groceries

After prediction, the application evaluates the savings level and provides basic financial recommendations.

### Project Workflow

```text
Customer Financial Data
          ↓
Data Preprocessing
          ↓
Feature Selection
          ↓
ML Model Training
          ↓
Model Evaluation
          ↓
Save Trained Model
          ↓
Streamlit Application
          ↓
Savings Prediction
          ↓
Financial Health Score
          ↓
Investment Recommendation
```

---

## ✨ Features

### 💰 Savings Prediction

Predicts the customer's expected savings using a trained Machine Learning model.

### 📊 Financial Health Score

Calculates the percentage of income represented by predicted savings:

```text
Financial Health Score =
(Predicted Savings / Income) × 100
```

### 📈 Savings Classification

The application categorizes savings into three levels:

|  Predicted Savings | Category             |
| -----------------: | -------------------- |
|         `< ₹5,000` | 🔴 Low Savings       |
| `₹5,000 – ₹19,999` | 🟡 Moderate Savings  |
|        `≥ ₹20,000` | 🟢 Excellent Savings |

### 💡 Investment Recommendations

Depending on the predicted savings level, the application suggests different financial options.

**Low Savings**

* Emergency Fund
* Fixed Deposit
* Savings Account
* Risk: Low

**Moderate Savings**

* SIP
* Mutual Funds
* Gold ETF
* Risk: Medium

**Excellent Savings**

* Index Funds
* Mutual Funds
* Stocks
* NPS
* Risk: High

### 🥧 Expense vs Savings Visualization

The application displays a pie chart showing the relationship between:

* Expenses
* Savings

---

## 🛠️ Tech Stack

### Programming Language

* Python

### Libraries

* Pandas
* Scikit-learn
* Joblib
* Matplotlib
* Streamlit

### Machine Learning

* Regression Model
* Feature preprocessing
* Model evaluation
* Model serialization using Joblib

---

## 📋 Input Features

| Feature                      | Description                          |
| ---------------------------- | ------------------------------------ |
| `Income`                     | Customer's total income              |
| `Desired_Savings_Percentage` | Desired percentage of income to save |
| `Disposable_Income`          | Income available after expenses      |
| `Transport`                  | Transportation expenses              |
| `Healthcare`                 | Healthcare-related expenses          |
| `Utilities`                  | Electricity, water, internet, etc.   |
| `Rent`                       | Monthly rent expense                 |
| `Groceries`                  | Grocery/food expenses                |

---

## 📤 Output

The application generates:

```text
Predicted Savings
        ↓
Savings Category
        ↓
Financial Recommendation
        ↓
Financial Health Score
        ↓
Expense vs Savings Chart
```

Example:

```text
Predicted Savings: ₹18,500.00

🟡 Moderate Savings

Recommendation:
✔ SIP
✔ Mutual Fund
✔ Gold ETF

Risk: Medium

Financial Health Score: 18.50%
```

---

## 📁 Project Structure

```text
AI_Personal_Finance_Advisor/
│
├── app.py
├── model.pkl
├── requirements.txt
├── README.md
│
├── notebooks/
│   └── model_training.ipynb
│
└── dataset/
    └── financial_data.csv
```

> The exact dataset and notebook names can be changed according to your repository structure.

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI_Personal_Finance_Advisor.git
```

### 2. Navigate to the Project

```bash
cd AI_Personal_Finance_Advisor
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Navigate to the directory containing `app.py`:

```bash
cd notebooks
```

Then run:

```bash
streamlit run app.py
```

If `app.py` is in the project root directory, simply run:

```bash
streamlit run app.py
```

---

## 📦 Requirements

Create a `requirements.txt` file containing:

```text
streamlit
pandas
scikit-learn
joblib
matplotlib
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## 🧠 Machine Learning Workflow

The Machine Learning pipeline follows these steps:

### 1. Data Collection

Collect customer income, savings goals, and expense-related information.

### 2. Data Preprocessing

* Handle missing values
* Check duplicate records
* Handle numerical features
* Analyze outliers
* Prepare features for model training

### 3. Exploratory Data Analysis

Analyze relationships between:

* Income and savings
* Expenses and savings
* Desired savings percentage and actual savings

### 4. Feature Selection

Important financial features are selected as input variables for the model.

### 5. Model Training

A regression model is trained to predict the savings amount.

### 6. Model Evaluation

The model can be evaluated using regression metrics such as:

* MAE
* MSE
* RMSE
* R² Score

### 7. Model Saving

The trained model is saved using Joblib:

```python
joblib.dump(model, "model.pkl")
```

### 8. Model Deployment

The saved model is loaded into the Streamlit application:

```python
model = joblib.load("model.pkl")
```

---

## 📊 Financial Health Score

The application calculates a simple savings-based financial health score:

```python
score = (saving / income) * 100
```

For example:

```text
Income = ₹50,000
Savings = ₹10,000

Financial Health Score =
(10,000 / 50,000) × 100

= 20%
```

This score represents the percentage of income being saved.

> This is a project-level financial indicator, not a professional financial health assessment.

---

## 🥧 Visualization

The application generates a pie chart using Matplotlib.

```python
labels = ["Expenses", "Savings"]

values = [
    income - saving,
    saving
]
```

The chart helps users visually understand the proportion of their income going toward expenses and savings.

---

## 💻 Running the Project on Windows

Example PowerShell commands:

```powershell
cd "C:\Users\Alok Kumar\OneDrive\Desktop"

dir

cd "AI_Personal_Finance_Advisor"

dir

cd notebooks

dir

streamlit run app.py
```

---

## 🔮 Future Improvements

The project can be improved by adding:

* 🤖 Multiple ML model comparison
* 📊 Interactive financial dashboard
* 📈 Expense trend analysis
* 🧠 SHAP-based model explainability
* 💬 AI-powered financial chatbot
* 🎯 Personalized savings goals
* 📅 Monthly/Yearly financial planning
* 🗄️ Database integration
* 🔐 User authentication
* 📥 CSV upload for bulk predictions
* ☁️ Cloud deployment
* 📱 Mobile-friendly interface
* 📊 Power BI financial dashboard
* 🧠 GenAI-based financial recommendations

---

## ⚠️ Disclaimer

This project is created for **educational and demonstration purposes**.

The investment recommendations provided by the application are basic rule-based suggestions and should **not be considered professional financial advice**.

Users should consult a qualified financial advisor before making real investment decisions.

---

## 🎯 Learning Outcomes

Through this project, I learned how to:

* Build a Machine Learning regression project
* Perform financial data preprocessing
* Select relevant features
* Train and evaluate ML models
* Save models using Joblib
* Load trained models into applications
* Build interactive applications using Streamlit
* Generate financial predictions
* Create financial health indicators
* Create data visualizations using Matplotlib
* Integrate Machine Learning with a web interface

---

## 👨‍💻 Author

**Alok Kumar**

B.Tech CSE (AI) Student

Interested in **Machine Learning, Deep Learning, NLP, and AI Engineering**.

---

## ⭐ Future Vision

The long-term goal of this project is to develop a complete **AI-powered Personal Finance Assistant** capable of analyzing income and expenses, predicting savings, setting financial goals, explaining spending patterns, and providing personalized financial insights.

