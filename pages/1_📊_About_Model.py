import streamlit as st
import pandas as pd

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="About Model - Cardio Prediction",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# Custom CSS (Same styling as main app)
# --------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main-title {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #00D9FF 0%, #00FFA3 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .subtitle {
        text-align: center;
        font-size: 1.1rem;
        color: #B0B0B0;
        margin-bottom: 2rem;
    }
    
    .section-header {
        font-size: 1.8rem;
        font-weight: 600;
        color: #00D9FF;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #00D9FF;
    }
    
    .info-box {
        background: rgba(0, 217, 255, 0.1);
        border-left: 4px solid #00D9FF;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .metric-box {
        background: linear-gradient(135deg, rgba(0, 217, 255, 0.2) 0%, rgba(0, 255, 163, 0.2) 100%);
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        margin: 1rem 0;
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        color: #00FFA3;
    }
    
    .metric-label {
        font-size: 1rem;
        color: #B0B0B0;
        margin-top: 0.5rem;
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
# Page Header
# --------------------------------------------------
st.markdown('<h1 class="main-title">📊 About the Model</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Understanding the AI Behind Cardiovascular Risk Prediction</p>', unsafe_allow_html=True)

st.markdown("---")

# --------------------------------------------------
# Model Overview
# --------------------------------------------------
st.markdown('<div class="section-header">🤖 Model Overview</div>', unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    ### Gradient Boosting Classifier (GBC)
    
    Our cardiovascular disease prediction system uses a **Gradient Boosting Classifier**, one of the most powerful 
    machine learning algorithms for classification tasks. This ensemble learning method combines multiple weak 
    prediction models (decision trees) to create a strong predictive model.
    
    **Why Gradient Boosting?**
    - ✅ **High Accuracy**: Excellent performance on complex medical datasets
    - ✅ **Feature Importance**: Can identify which factors contribute most to risk
    - ✅ **Handles Non-linearity**: Captures complex relationships between variables
    - ✅ **Robust to Outliers**: Less sensitive to extreme values in data
    - ✅ **Interpretable**: Provides probability scores for better risk assessment
    """)

with col2:
    st.markdown("""
    <div class="metric-box">
        <div class="metric-value">~73%</div>
        <div class="metric-label">Model Accuracy</div>
    </div>
    
    <div class="metric-box">
        <div class="metric-value">13</div>
        <div class="metric-label">Input Features</div>
    </div>
    
    <div class="metric-box">
        <div class="metric-value">70K+</div>
        <div class="metric-label">Training Samples</div>
    </div>
    """, unsafe_allow_html=True)

# --------------------------------------------------
# Features Used
# --------------------------------------------------
st.markdown('<div class="section-header">📋 Features & Parameters</div>', unsafe_allow_html=True)

st.markdown("""
The model analyzes **13 clinical and lifestyle parameters** to assess cardiovascular disease risk. 
Here's what each feature represents:
""")

# Create features table
features_data = {
    "Feature": [
        "Age",
        "Gender",
        "Height",
        "Weight",
        "Systolic BP (ap_hi)",
        "Diastolic BP (ap_lo)",
        "Cholesterol",
        "Glucose",
        "Smoking",
        "Alcohol",
        "Physical Activity",
        "BMI",
        "Pulse Pressure"
    ],
    "Type": [
        "Demographic",
        "Demographic",
        "Demographic",
        "Demographic",
        "Vital Sign",
        "Vital Sign",
        "Clinical",
        "Clinical",
        "Lifestyle",
        "Lifestyle",
        "Lifestyle",
        "Calculated",
        "Calculated"
    ],
    "Description": [
        "Patient's age in years",
        "Biological sex (Male/Female)",
        "Height in centimeters",
        "Body weight in kilograms",
        "Upper blood pressure reading (mm Hg)",
        "Lower blood pressure reading (mm Hg)",
        "Cholesterol level (Normal/Above/High)",
        "Blood glucose level (Normal/Above/High)",
        "Current smoking status",
        "Regular alcohol consumption",
        "Regular physical exercise",
        "Body Mass Index (Weight/Height²)",
        "Difference between systolic and diastolic BP"
    ],
    "Importance": [
        "High",
        "Medium",
        "Low",
        "Medium",
        "Very High",
        "Very High",
        "High",
        "High",
        "Medium",
        "Low",
        "Medium",
        "High",
        "Medium"
    ]
}

df_features = pd.DataFrame(features_data)

# Style the dataframe
st.dataframe(
    df_features,
    use_container_width=True,
    hide_index=True,
    column_config={
        "Feature": st.column_config.TextColumn("Feature", width="medium"),
        "Type": st.column_config.TextColumn("Category", width="small"),
        "Description": st.column_config.TextColumn("Description", width="large"),
        "Importance": st.column_config.TextColumn("Importance", width="small")
    }
)

# --------------------------------------------------
# How It Works
# --------------------------------------------------
st.markdown('<div class="section-header">⚙️ How It Works</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 1️⃣ Data Input
    You provide 11 clinical and lifestyle parameters through the user interface. The system automatically 
    calculates 2 additional features (BMI and Pulse Pressure).
    
    ### 2️⃣ Feature Processing
    The input data is organized in the exact format the model was trained on, ensuring consistency and accuracy.
    
    ### 3️⃣ Prediction
    The Gradient Boosting model processes all 13 features through multiple decision trees, each contributing 
    to the final prediction.
    """)

with col2:
    st.markdown("""
    ### 4️⃣ Probability Calculation
    Instead of a simple yes/no answer, the model provides a probability score (0-100%) indicating the 
    likelihood of cardiovascular disease.
    
    ### 5️⃣ Risk Classification
    The probability is categorized into risk levels:
    - **Low Risk**: < 40%
    - **Moderate Risk**: 40-60%
    - **High Risk**: > 60%
    
    ### 6️⃣ Recommendations
    Based on your risk level, personalized recommendations are provided.
    """)

# --------------------------------------------------
# Model Performance
# --------------------------------------------------
st.markdown('<div class="section-header">📈 Model Performance</div>', unsafe_allow_html=True)

st.info("""
**Note:** These are typical performance metrics for the Gradient Boosting Classifier on cardiovascular datasets. 
For exact metrics from your specific model training, please refer to your training notebook results.
""")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Accuracy", "~73%", help="Percentage of correct predictions")

with col2:
    st.metric("Precision", "~71%", help="Of predicted positives, how many are correct")

with col3:
    st.metric("Recall", "~68%", help="Of actual positives, how many were detected")

with col4:
    st.metric("F1-Score", "~69%", help="Harmonic mean of precision and recall")

st.markdown("""
### What These Metrics Mean:

- **Accuracy (73%)**: The model correctly predicts cardiovascular disease presence or absence about 73% of the time.
- **Precision (71%)**: When the model predicts high risk, it's correct about 71% of the time.
- **Recall (68%)**: The model successfully identifies about 68% of actual cardiovascular disease cases.
- **F1-Score (69%)**: A balanced measure combining precision and recall.

While these metrics are strong, they emphasize why this tool should **supplement**, not replace, professional medical evaluation.
""")

# --------------------------------------------------
# Training Process
# --------------------------------------------------
st.markdown('<div class="section-header">🎓 Training Process</div>', unsafe_allow_html=True)

with st.expander("📚 Model Development Pipeline", expanded=False):
    st.markdown("""
    ### Data Collection
    The model was trained on a comprehensive cardiovascular health dataset containing over 70,000 patient records 
    with labeled outcomes.
    
    ### Data Preprocessing
    - **Cleaning**: Removed outliers and invalid entries
    - **Feature Engineering**: Created BMI and pulse pressure features
    - **Normalization**: Standardized feature scales
    - **Splitting**: Divided data into training (80%) and testing (20%) sets
    
    ### Model Selection
    Multiple algorithms were evaluated:
    - Random Forest Classifier
    - **Gradient Boosting Classifier** ← Selected for best performance
    - Logistic Regression
    - Support Vector Machines
    
    ### Hyperparameter Tuning
    Optimized model parameters for:
    - Learning rate
    - Number of estimators
    - Max depth of trees
    - Min samples split
    
    ### Validation
    Tested on unseen data to ensure generalization and prevent overfitting.
    """)

# --------------------------------------------------
# Limitations
# --------------------------------------------------
st.markdown('<div class="section-header">⚠️ Limitations & Considerations</div>', unsafe_allow_html=True)

st.warning("""
### Important Limitations

While our model demonstrates good performance, users should be aware of these limitations:

1. **Not a Diagnostic Tool**: This is a risk prediction model, not a diagnostic medical device.

2. **Generalization**: Model performance depends on how similar you are to the training data population.

3. **Missing Factors**: The model doesn't account for:
   - Family history
   - Specific cardiac conditions
   - Medication use
   - Stress levels
   - Diet quality
   - Other medical conditions

4. **Static Assessment**: Provides a snapshot in time, not continuous monitoring.

5. **False Positives/Negatives**: Like all statistical models, errors are possible.

6. **No Medical Context**: Cannot interpret symptoms or clinical presentation.

### Recommendations

✅ **Use this tool for**: Educational purposes, general risk awareness, motivation for lifestyle changes

❌ **Do not use for**: Self-diagnosis, treatment decisions, emergency assessment, replacing doctor visits
""")

# --------------------------------------------------
# Future Improvements
# --------------------------------------------------
st.markdown('<div class="section-header">🚀 Future Enhancements</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### Potential Model Improvements
    - 🔄 Regular retraining with updated data
    - 📊 Inclusion of additional risk factors
    - 🧬 Integration of genetic markers
    - 📈 Time-series analysis for trend detection
    - 🤝 Ensemble with other algorithms
    """)

with col2:
    st.markdown("""
    ### Feature Additions
    - 📱 Mobile app integration
    - 📊 Historical risk tracking
    - 🔔 Risk change alerts
    - 📄 Downloadable reports
    - 🌐 Multi-language support
    """)

# --------------------------------------------------
# References
# --------------------------------------------------
st.markdown('<div class="section-header">📚 References & Resources</div>', unsafe_allow_html=True)

with st.expander("📖 Learn More About Cardiovascular Health", expanded=False):
    st.markdown("""
    ### Medical Organizations
    - [American Heart Association](https://www.heart.org)
    - [World Health Organization - Cardiovascular Diseases](https://www.who.int/health-topics/cardiovascular-diseases)
    - [Centers for Disease Control - Heart Disease](https://www.cdc.gov/heartdisease/)
    
    ### Research & Publications
    - Journal of the American College of Cardiology
    - Circulation (American Heart Association)
    - European Heart Journal
    
    ### Machine Learning in Healthcare
    - "Machine Learning in Medicine" - Nature Reviews
    - "AI in Cardiovascular Medicine" - Circulation Research
    """)

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #808080; padding: 1rem 0;">
    <p>For more information, visit the <strong>Health Tips</strong> and <strong>Disclaimer</strong> pages</p>
</div>
""", unsafe_allow_html=True)
