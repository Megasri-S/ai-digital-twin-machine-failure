# ============================================================
# app.py — STREAMLIT DASHBOARD
# AI Digital Twin for Machine Failure Simulation
# ============================================================
# HOW TO RUN:
#   1. Open your terminal / command prompt
#   2. Navigate to your project folder:
#      cd path/to/your/project
#   3. Install streamlit (if not already):
#      pip install streamlit
#   4. Run the app:
#      streamlit run app.py
#   5. Your browser will open automatically at localhost:8501
# ============================================================

import streamlit as st
import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# ---- PAGE CONFIGURATION ----
st.set_page_config(
    page_title="AI Digital Twin — Machine Failure Simulator",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---- LOAD THE TRAINED MODEL ----
@st.cache_resource   # cache so we don't reload every time
def load_model():
    try:
        model = joblib.load('model/failure_prediction_model.pkl')
        return model
    except FileNotFoundError:
        st.error("❌ Model file not found! Please run the training notebook first.")
        return None

model = load_model()

# ---- HELPER FUNCTIONS ----
def predict_status(temp, vib, load, runtime):
    """Returns prediction result dictionary."""
    if model is None:
        return None
    reading = pd.DataFrame({
        'Temperature':   [temp],
        'Vibration':     [vib],
        'Load':          [load],
        'Runtime_Hours': [runtime]
    })
    pred = model.predict(reading)[0]
    prob = model.predict_proba(reading)[0][1] * 100
    
    if pred == 1:
        if prob > 80:
            return {'status': 'CRITICAL', 'label': '🔴 Critical Failure Risk',
                    'color': '#F44336', 'prob': prob, 'rate': 0,
                    'action': 'STOP machine immediately! Call maintenance.'}
        else:
            return {'status': 'WARNING', 'label': '🟡 Failure Warning',
                    'color': '#FF9800', 'prob': prob, 'rate': 65,
                    'action': 'Schedule maintenance within 2 hours.'}
    else:
        if prob < 20:
            return {'status': 'HEALTHY', 'label': '🟢 Machine Healthy',
                    'color': '#4CAF50', 'prob': prob, 'rate': 100,
                    'action': 'Normal operation. Continue monitoring.'}
        else:
            return {'status': 'MONITOR', 'label': '🔵 Monitor Closely',
                    'color': '#2196F3', 'prob': prob, 'rate': 85,
                    'action': 'Approaching risk zone. Increase check frequency.'}

# ============================================================
# DASHBOARD LAYOUT
# ============================================================

# --- HEADER ---
st.title("🏭 AI-Driven Digital Twin")
st.subheader("Machine Failure Simulation Dashboard")
st.markdown("---")

# --- SIDEBAR: INPUT CONTROLS ---
st.sidebar.header("⚙️ Machine Sensor Controls")
st.sidebar.markdown("Adjust the sliders to simulate real-time sensor readings:")

machine_id = st.sidebar.selectbox(
    "Select Machine",
    ["Machine M-001 (Line A)", "Machine M-002 (Line B)", "Machine M-003 (Line C)"]
)

temperature = st.sidebar.slider(
    "🌡 Temperature (°C)",
    min_value=40.0, max_value=120.0, value=75.0, step=0.5,
    help="Normal range: 60–90°C. Above 95°C = danger zone!"
)

vibration = st.sidebar.slider(
    "📳 Vibration (mm/s)",
    min_value=0.5, max_value=8.0, value=2.5, step=0.1,
    help="Normal range: 1–4 mm/s. Above 5 = warning!"
)

load = st.sidebar.slider(
    "⚙️ Load (%)",
    min_value=10.0, max_value=100.0, value=60.0, step=1.0,
    help="Normal range: 40–80%. Above 85% = overloaded!"
)

runtime_hours = st.sidebar.slider(
    "⏱ Runtime Hours",
    min_value=100.0, max_value=5000.0, value=1500.0, step=100.0,
    help="Higher hours = more wear and higher failure risk."
)

simulate_failure = st.sidebar.button("💥 Simulate Machine Failure!", type="primary")

# If user clicks "Simulate Failure", override sliders with critical values
if simulate_failure:
    temperature    = 105.0
    vibration      = 6.8
    load           = 94.0
    runtime_hours  = 4700.0
    st.sidebar.error("⚠️ Failure scenario injected!")

# ---- MAKE PREDICTION ----
result = predict_status(temperature, vibration, load, runtime_hours)

# ============================================================
# MAIN DASHBOARD CONTENT
# ============================================================

if result:
    # --- ROW 1: STATUS + METRICS ---
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("🌡 Temperature", f"{temperature:.1f}°C",
                  delta=f"{temperature - 75:.1f}°C from normal")
    with col2:
        st.metric("📳 Vibration", f"{vibration:.1f} mm/s",
                  delta=f"{vibration - 2.5:.1f} from normal")
    with col3:
        st.metric("⚙ Load", f"{load:.0f}%",
                  delta=f"{load - 60:.0f}% from normal")
    with col4:
        st.metric("⏱ Runtime", f"{runtime_hours:.0f} hrs")
    with col5:
        st.metric("⚡ Failure Risk", f"{result['prob']:.1f}%")

    st.markdown("---")

    # --- ROW 2: STATUS CARD + GAUGE ---
    col_a, col_b = st.columns([1, 1])

    with col_a:
        # Status card with colored background
        bg_color = result['color'] + '22'  # light transparent version
        st.markdown(f"""
        <div style="
            background-color: {bg_color};
            border-left: 6px solid {result['color']};
            border-radius: 8px;
            padding: 20px;
            margin: 10px 0;
        ">
            <h2 style="color: {result['color']}; margin: 0;">
                {result['label']}
            </h2>
            <p style="font-size: 16px; margin-top: 10px;">
                <strong>Machine:</strong> {machine_id}
            </p>
            <p style="font-size: 16px;">
                <strong>Failure Probability:</strong> {result['prob']:.1f}%
            </p>
            <p style="font-size: 16px; color: #333;">
                <strong>Recommended Action:</strong><br>
                {result['action']}
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        # Simple production output visualization
        prod_rate = result['rate']
        fig, ax = plt.subplots(figsize=(5, 3))
        
        colors = ['#4CAF50' if prod_rate >= 85 else
                  '#FF9800' if prod_rate >= 50 else '#F44336']
        
        bars = ax.barh(['Production\nOutput'], [prod_rate],
                       color=colors[0], height=0.4, edgecolor='white')
        ax.barh(['Production\nOutput'], [100 - prod_rate],
                left=[prod_rate], color='#EEEEEE', height=0.4, edgecolor='white')
        
        ax.text(prod_rate / 2, 0, f'{prod_rate}%',
                ha='center', va='center', fontsize=22,
                fontweight='bold', color='white')
        
        ax.set_xlim(0, 100)
        ax.set_xlabel('Production Capacity (%)', fontsize=11)
        ax.set_title(f'Production Output — {machine_id}', fontweight='bold')
        ax.spines[['top','right','left']].set_visible(False)
        ax.set_yticks([])
        
        st.pyplot(fig)
        plt.close()

    st.markdown("---")

    # --- ROW 3: DIGITAL TWIN OUTPUT ---
    st.subheader("🔄 Digital Twin Production Impact")

    base_output = 100
    actual_output = base_output * (result['rate'] / 100)
    lost_output   = base_output - actual_output
    revenue_loss  = lost_output * 50

    col_x, col_y, col_z = st.columns(3)
    with col_x:
        st.metric("Max Output/hr",    f"{base_output} units")
    with col_y:
        st.metric("Actual Output/hr", f"{actual_output:.0f} units",
                  delta=f"-{lost_output:.0f} lost")
    with col_z:
        st.metric("Revenue Loss/hr",  f"${revenue_loss:,.0f}",
                  delta=f"${revenue_loss:.0f} lost" if revenue_loss > 0 else None)

# --- FOOTER ---
st.markdown("---")
st.markdown(
    "*Proof of Concept · AI Digital Twin · Smart Factory Initiative*"
)