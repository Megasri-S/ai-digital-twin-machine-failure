# 🏭 AI Digital Twin for Predictive Maintenance

This project is a simple proof-of-concept where I built a digital twin of an industrial machine using machine learning.  
The idea is to simulate real-time sensor data and predict whether a machine is likely to fail — before it actually does.

Along with prediction, the system also shows how machine health affects production output, making it easier to understand the business impact.

---

## 📌 What this project does

- Simulates machine sensor data (temperature, vibration, load, runtime)
- Uses a trained ML model to predict failure risk
- Displays results in a live interactive dashboard
- Shows production impact based on machine condition

---

## 🎯 Why this matters

In real industries, unexpected machine failures can lead to huge losses and downtime.  
With predictive systems like this, companies can:

- Detect issues early  
- Schedule maintenance in advance  
- Avoid sudden breakdowns  

This project is a small step towards that idea.

---

## 🔧 Features

- Machine learning model (Random Forest) for prediction  
- Real-time simulation using sliders  
- Failure probability with risk levels  
- Digital twin logic (healthy → critical states)  
- Production output and loss visualization  
- Interactive UI built using Streamlit  

---

## 📊 Model Performance *(on synthetic data)*

- Accuracy: ~95%  
- Precision: ~93%  
- Recall: ~96%  

---

## 🖥 Dashboard Preview

*![Dashboard](screenshots/dashboard_preview.png)*


---

## 🚀 How to run this project

1. Clone the repository

2. Install required libraries: python -m pip install -r requirements.txt

3. Run the app: python -m streamlit run app.py


---

## 💡 Digital Twin Logic

| Status      | Output | Meaning |
|------------|--------|--------|
| 🟢 Healthy  | 100%   | Machine working normally |
| 🔵 Monitor  | 85%    | Slight risk, observe closely |
| 🟡 Warning  | 65%    | Maintenance needed soon |
| 🔴 Critical | 0%     | Immediate failure risk |

---

## 🧠 Tech stack

- Python  
- Scikit-learn  
- Pandas, NumPy  
- Matplotlib  
- Streamlit  

---

## 🔮 What I can improve next

- Connect with real-time IoT data  
- Add deep learning models  
- Deploy the app online  
- Add alerts (email / notifications)  
- Use explainable AI (like SHAP)  

---

## 👤 Author

**Megasri S**    

🔗 LinkedIn: https://www.linkedin.com/in/megasri-sankarram-391467213  
📧 Email: megasrisankarram@gmail.com  

---

⭐ If you found this project interesting, feel free to star it!
