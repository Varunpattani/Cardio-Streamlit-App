import streamlit as st
import pickle
import numpy as np
import plotly.graph_objects as go

# --------------------------------------------------
# Page Config (MUST be first Streamlit command)
# --------------------------------------------------
st.set_page_config(
    page_title="Cardio Disease Prediction",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# Custom CSS for Premium UI
# --------------------------------------------------
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    /* Global Styling */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main Title Styling */
    .main-title {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #00D9FF 0%, #00FFA3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
        animation: fadeInDown 0.8s ease-out;
    }
    
    .subtitle {
        text-align: center;
        font-size: 1.2rem;
        color: #B0B0B0;
        margin-bottom: 2rem;
        animation: fadeIn 1s ease-out;
    }
    
    /* Card Styling with Glassmorphism */
    .glass-card {
        background: rgba(30, 37, 48, 0.7);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin: 1rem 0;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(0, 217, 255, 0.2);
    }
    
    /* Section Headers */
    .section-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #00D9FF;
        margin-bottom: 1rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #00D9FF;
    }
    
    /* Risk Badge Styling */
    .risk-badge {
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        font-size: 1.8rem;
        font-weight: 700;
        margin: 2rem 0;
        animation: scaleIn 0.5s ease-out;
    }
    
    .risk-low {
        background: linear-gradient(135deg, #00FFA3 0%, #00D9FF 100%);
        color: #0E1117;
    }
    
    .risk-moderate {
        background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
        color: #0E1117;
    }
    
    .risk-high {
        background: linear-gradient(135deg, #FF4444 0%, #CC0000 100%);
        color: #FFFFFF;
    }
    
    /* Metric Cards */
    .metric-card {
        background: rgba(0, 217, 255, 0.1);
        border-left: 4px solid #00D9FF;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    
    /* Input Field Enhancement */
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select {
        border-radius: 10px;
        border: 1px solid rgba(0, 217, 255, 0.3);
        transition: all 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #00D9FF;
        box-shadow: 0 0 10px rgba(0, 217, 255, 0.3);
    }
    
    /* Button Styling */
    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #00D9FF 0%, #00FFA3 100%);
        color: #0E1117;
        font-weight: 700;
        font-size: 1.2rem;
        padding: 0.8rem 2rem;
        border-radius: 15px;
        border: none;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 217, 255, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 217, 255, 0.6);
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes scaleIn {
        from {
            opacity: 0;
            transform: scale(0.9);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    /* Sidebar Enhancement */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1E2530 0%, #0E1117 100%);
    }
    
    /* Info Box Styling */
    .stAlert {
        border-radius: 15px;
        border: none;
    }
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Custom Navigation
# --------------------------------------------------
nav_col1, nav_col2, nav_col3, nav_col4 = st.columns(4)
with nav_col1:
    if st.button("🏠 Home", key="nav_home", use_container_width=True):
        st.switch_page("app.py")
with nav_col2:
    if st.button("📊 About Model", key="nav_about", use_container_width=True):
        st.switch_page("pages/1_📊_About_Model.py")
with nav_col3:
    if st.button("💚 Health Tips", key="nav_tips", use_container_width=True):
        st.switch_page("pages/2_💚_Health_Tips.py")
with nav_col4:
    if st.button("⚖️ Disclaimer", key="nav_disclaimer", use_container_width=True):
        st.switch_page("pages/3_⚖️_Disclaimer.py")

st.markdown("---")

# --------------------------------------------------
# Load Model (Cached)
# --------------------------------------------------
@st.cache_resource
def load_model():
    with open("cardio_model.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# --------------------------------------------------
# Helper Functions
# --------------------------------------------------
def create_risk_gauge(probability):
    """Create an animated risk gauge using Plotly"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = probability * 100,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Risk Score", 'font': {'size': 24, 'color': '#FAFAFA'}},
        number = {'suffix': "%", 'font': {'size': 40, 'color': '#FAFAFA'}},
        gauge = {
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "#FAFAFA"},
            'bar': {'color': "#00D9FF"},
            'bgcolor': "rgba(30, 37, 48, 0.5)",
            'borderwidth': 2,
            'bordercolor': "#FAFAFA",
            'steps': [
                {'range': [0, 40], 'color': 'rgba(0, 255, 163, 0.3)'},
                {'range': [40, 60], 'color': 'rgba(255, 215, 0, 0.3)'},
                {'range': [60, 100], 'color': 'rgba(255, 68, 68, 0.3)'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 60
            }
        }
    ))
    
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={'color': "#FAFAFA", 'family': "Inter"},
        height=300,
        margin=dict(l=20, r=20, t=50, b=20)
    )
    
    return fig

def get_bmi_category(bmi):
    """Return BMI category and color"""
    if bmi < 18.5:
        return "Underweight", "#00D9FF"
    elif bmi < 25:
        return "Normal", "#00FFA3"
    elif bmi < 30:
        return "Overweight", "#FFD700"
    else:
        return "Obese", "#FF4444"

def get_bp_status(systolic, diastolic):
    """Return blood pressure status and color"""
    if systolic < 120 and diastolic < 80:
        return "Normal", "#00FFA3"
    elif systolic < 130 and diastolic < 80:
        return "Elevated", "#FFD700"
    elif systolic < 140 or diastolic < 90:
        return "High (Stage 1)", "#FFA500"
    else:
        return "High (Stage 2)", "#FF4444"

# --------------------------------------------------
# App Header
# --------------------------------------------------
st.markdown('<h1 class="main-title">❤️ Cardiovascular Disease Predictor</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">AI-Powered Risk Assessment Using Clinical Parameters</p>', unsafe_allow_html=True)

# --------------------------------------------------
# Sidebar Information
# --------------------------------------------------
# Sidebar removed for custom navigation

# --------------------------------------------------
# Main Content
# --------------------------------------------------
st.markdown("---")

# Input Section with Organized Layout
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="section-header">👤 Demographics</div>', unsafe_allow_html=True)
    
    age = st.number_input("Age (years)", min_value=1, max_value=120, value=50, help="Your current age")
    
    gender = st.selectbox(
        "Gender",
        options=[0, 1],
        format_func=lambda x: "👩 Female" if x == 0 else "👨 Male"
    )
    
    height = st.number_input("Height (cm)", min_value=100, max_value=250, value=170, help="Your height in centimeters")
    weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=70, help="Your weight in kilograms")
    
    # Calculate and display BMI
    height_m = height / 100
    bmi = round(weight / (height_m ** 2), 2)
    bmi_category, bmi_color = get_bmi_category(bmi)
    
    st.markdown(f"""
    <div class="metric-card">
        <strong>📊 BMI:</strong> {bmi} <span style="color: {bmi_color};">({bmi_category})</span>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown('<div class="section-header">🩺 Vital Signs</div>', unsafe_allow_html=True)
    
    ap_hi = st.number_input("Systolic BP (mm Hg)", min_value=80, max_value=250, value=120, help="Upper blood pressure reading")
    ap_lo = st.number_input("Diastolic BP (mm Hg)", min_value=40, max_value=150, value=80, help="Lower blood pressure reading")
    
    # Calculate and display BP status
    pulse_pressure = ap_hi - ap_lo
    bp_status, bp_color = get_bp_status(ap_hi, ap_lo)
    
    st.markdown(f"""
    <div class="metric-card">
        <strong>💓 Blood Pressure:</strong> <span style="color: {bp_color};">{bp_status}</span><br>
        <strong>📈 Pulse Pressure:</strong> {pulse_pressure} mm Hg
    </div>
    """, unsafe_allow_html=True)
    
    cholesterol = st.selectbox(
        "Cholesterol Level",
        options=[1, 2, 3],
        format_func=lambda x: {1: "✅ Normal", 2: "⚠️ Above Normal", 3: "🚨 High"}[x]
    )
    
    gluc = st.selectbox(
        "Glucose Level",
        options=[1, 2, 3],
        format_func=lambda x: {1: "✅ Normal", 2: "⚠️ Above Normal", 3: "🚨 High"}[x]
    )

st.markdown("---")

# Lifestyle Factors
st.markdown('<div class="section-header">🏃 Lifestyle Factors</div>', unsafe_allow_html=True)

col3, col4, col5 = st.columns(3)

with col3:
    smoke = st.selectbox("🚬 Smoking", options=[0, 1], format_func=lambda x: "No" if x == 0 else "Yes")

with col4:
    alco = st.selectbox("🍺 Alcohol Intake", options=[0, 1], format_func=lambda x: "No" if x == 0 else "Yes")

with col5:
    active = st.selectbox("💪 Physically Active", options=[0, 1], format_func=lambda x: "No" if x == 0 else "Yes")

st.markdown("---")

# --------------------------------------------------
# Prediction Button and Results
# --------------------------------------------------
if st.button("🔍 Analyze Cardiovascular Risk", use_container_width=True):
    # Prepare input data
    input_data = np.array([[
        age, gender, height, weight, ap_hi, ap_lo,
        cholesterol, gluc, smoke, alco, active,
        bmi, pulse_pressure
    ]])
    
    # Make prediction
    probability = model.predict_proba(input_data)[0][1]
    
    # Display results in columns
    result_col1, result_col2 = st.columns([1, 1])
    
    with result_col1:
        # Risk gauge
        st.plotly_chart(create_risk_gauge(probability), use_container_width=True)
    
    with result_col2:
        st.markdown("### 📊 Risk Assessment")
        
        # Determine risk level
        if probability < 0.40:
            risk_level = "Low Risk"
            risk_class = "risk-low"
            icon = "✅"
            message = "Your cardiovascular risk appears to be low based on the provided parameters."
            recommendations = [
                "Maintain your healthy lifestyle",
                "Continue regular physical activity",
                "Keep up with routine health check-ups"
            ]
        elif probability < 0.60:
            risk_level = "Moderate Risk"
            risk_class = "risk-moderate"
            icon = "⚠️"
            message = "You have a moderate cardiovascular risk. Consider lifestyle modifications."
            recommendations = [
                "Consult with a healthcare provider",
                "Focus on diet and exercise improvements",
                "Monitor blood pressure regularly",
                "Consider reducing sodium intake"
            ]
        else:
            risk_level = "High Risk"
            risk_class = "risk-high"
            icon = "🚨"
            message = "Your cardiovascular risk is elevated. Please consult a healthcare professional."
            recommendations = [
                "**Seek medical attention promptly**",
                "Discuss preventive medications with your doctor",
                "Make significant lifestyle changes",
                "Monitor vital signs closely"
            ]
        
        # Display risk badge
        st.markdown(f"""
        <div class="risk-badge {risk_class}">
            {icon} {risk_level}<br>
            <span style="font-size: 1.2rem;">Risk Probability: {probability:.1%}</span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"**Assessment:** {message}")
    
    # Recommendations
    st.markdown("---")
    st.markdown("### 💡 Personalized Recommendations")
    
    for i, rec in enumerate(recommendations, 1):
        st.markdown(f"{i}. {rec}")
    
    # Additional information
    st.markdown("---")
    st.info("""
    **📌 Important Note:**
    
    This tool provides a **statistical risk estimation** based on machine learning analysis of clinical parameters. 
    It is **NOT a medical diagnosis** and should not replace professional medical advice, diagnosis, or treatment.
    
    Always consult with qualified healthcare providers for medical decisions.
    """)
    
    # Emergency warning
    if probability >= 0.70:
        st.error("""
        **🚨 IMPORTANT:** If you're experiencing chest pain, shortness of breath, or other cardiac symptoms, 
        seek emergency medical attention immediately. Call emergency services.
        """)

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #808080; padding: 2rem 0;">
    <p>Powered by Machine Learning | Gradient Boosting Classifier</p>
    <p style="font-size: 0.9rem;">For educational and informational purposes only</p>
</div>
""", unsafe_allow_html=True)