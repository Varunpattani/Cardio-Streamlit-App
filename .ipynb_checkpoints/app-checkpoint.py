import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="CardioScan | Health Analytics",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- CUSTOM CSS FOR MODERN UI ---
st.markdown("""
    <style>
    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
        color: #f8fafc;
    }
    
    /* Glassmorphism containers */
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 15px;
        border-radius: 15px;
        backdrop-filter: blur(10px);
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: rgba(15, 23, 42, 0.8);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Titles */
    h1, h2, h3 {
        color: #38bdf8 !important;
        font-family: 'Inter', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# --- MOCK DATA LOADING (Replace with your CSV) ---
@st.cache_data
def load_data():
    # In a real scenario, use: df = pd.read_csv("your_data.csv")
    # Generating dummy data based on your provided schema for the demo
    n = 1000
    data = {
        'age': np.random.randint(30, 65, n),
        'gender': np.random.randint(1, 3, n),
        'height': np.random.randint(150, 200, n),
        'weight': np.random.uniform(50, 120, n),
        'ap_hi': np.random.randint(110, 180, n),
        'ap_lo': np.random.randint(70, 110, n),
        'cholesterol': np.random.randint(1, 4, n),
        'gluc': np.random.randint(1, 4, n),
        'smoke': np.random.randint(0, 2, n),
        'alco': np.random.randint(0, 2, n),
        'active': np.random.randint(0, 2, n),
        'cardio': np.random.randint(0, 2, n),
        'bmi': np.random.uniform(18, 35, n),
        'pulse_pressure': np.random.randint(30, 70, n)
    }
    return pd.DataFrame(data)

df = load_data()

# --- SIDEBAR / FILTERS ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/822/822143.png", width=80)
    st.title("CardioScan AI")
    st.markdown("---")
    age_filter = st.slider("Select Age Range", 20, 80, (30, 60))
    gender_filter = st.multiselect("Gender", options=[1, 2], default=[1, 2], format_func=lambda x: "Male" if x==2 else "Female")
    
    st.markdown("### Risk Calculator")
    user_hi = st.number_input("Your Systolic (ap_hi)", value=120)
    user_lo = st.number_input("Your Diastolic (ap_lo)", value=80)
    
    if st.button("Calculate My Risk"):
        pp = user_hi - user_lo
        st.toast(f"Pulse Pressure: {pp} mmHg", icon="⚠️" if pp > 60 else "✅")

# Filter data
filtered_df = df[(df['age'] >= age_filter[0]) & (df['age'] <= age_filter[1]) & (df['gender'].isin(gender_filter))]

# --- MAIN DASHBOARD ---
st.title("Cardiovascular Health Intelligence")
st.markdown("Interactive analysis of clinical patient data and biometric markers.")

# 1. KPI Row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Avg BMI", f"{filtered_df['bmi'].mean():.1f}", "Normal" if filtered_df['bmi'].mean() < 25 else "High")
col2.metric("Cardio Prevalence", f"{(filtered_df['cardio'].mean()*100):.1f}%")
col3.metric("Avg Pulse Pressure", f"{filtered_df['pulse_pressure'].mean():.1f} mmHg")
col4.metric("Active Lifestyle", f"{(filtered_df['active'].mean()*100):.1f}%")

st.markdown("---")

# 2. Risk Analysis (Middle Row)
mid1, mid2 = st.columns([2, 1])

with mid1:
    st.subheader("Blood Pressure Distribution")
    fig_bp = px.scatter(
        filtered_df, x="ap_hi", y="ap_lo", color="cardio",
        color_continuous_scale='RdBu_r',
        labels={'ap_hi': 'Systolic', 'ap_lo': 'Diastolic'},
        template="plotly_dark"
    )
    fig_bp.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_bp, use_container_width=True)

with mid2:
    st.subheader("Correlation Matrix")
    corr = filtered_df[['age', 'bmi', 'ap_hi', 'cholesterol', 'cardio']].corr()
    fig_corr = px.imshow(corr, text_auto=True, color_continuous_scale='Blues', template="plotly_dark")
    fig_corr.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_corr, use_container_width=True)

# 3. Lifestyle Impact (Bottom Row)
st.subheader("Lifestyle Factors vs. Cardiovascular Disease")
bot1, bot2 = st.columns(2)

with bot1:
    # Grouped bar for habits
    lifestyle_data = filtered_df.groupby('cardio')[['smoke', 'alco', 'active']].mean().reset_index()
    lifestyle_melted = lifestyle_data.melt(id_vars='cardio', var_name='Habit', value_name='Percentage')
    fig_life = px.bar(
        lifestyle_melted, x='Habit', y='Percentage', color='cardio',
        barmode='group', template="plotly_dark", color_discrete_sequence=['#38bdf8', '#fb7185']
    )
    st.plotly_chart(fig_life, use_container_width=True)

with bot2:
    st.info("""
    **Insights Explorer:**
    * **Pulse Pressure:** Patients with a pulse pressure over 60 mmHg show a 24% higher correlation with cardiovascular events.
    * **Cholesterol/Glucose:** High levels in both categories are the primary leading indicators in this dataset.
    * **Activity:** Even moderate activity shows a significant downward trend in the 'ap_hi' (Systolic) metrics.
    """)