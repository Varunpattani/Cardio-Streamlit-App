import streamlit as st
from datetime import datetime

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="Disclaimer - Cardio Prediction",
    page_icon="⚖️",
    layout="wide"
)

# --------------------------------------------------
# Custom CSS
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
        background: linear-gradient(135deg, #FFD700 0%, #FFA500 100%);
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
        color: #FFD700;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #FFD700;
    }
    
    .disclaimer-box {
        background: rgba(255, 215, 0, 0.1);
        border: 2px solid #FFD700;
        padding: 2rem;
        border-radius: 15px;
        margin: 1.5rem 0;
    }
    
    .warning-box {
        background: rgba(255, 68, 68, 0.1);
        border-left: 4px solid #FF4444;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .legal-text {
        color: #B0B0B0;
        font-size: 0.95rem;
        line-height: 1.8;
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
st.markdown('<h1 class="main-title">⚖️ Legal Disclaimer</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Important Information About This Tool</p>', unsafe_allow_html=True)

st.markdown("---")

# --------------------------------------------------
# Critical Warning
# --------------------------------------------------
st.error("""
### 🚨 CRITICAL NOTICE

**This is NOT a Medical Device or Diagnostic Tool**

This cardiovascular disease prediction tool is provided for **educational and informational purposes ONLY**. 
It is not intended to diagnose, treat, cure, or prevent any disease or medical condition.

**ALWAYS consult with qualified healthcare professionals for medical advice, diagnosis, and treatment.**
""")

# --------------------------------------------------
# Medical Disclaimer
# --------------------------------------------------
st.markdown('<div class="section-header">🏥 Medical Disclaimer</div>', unsafe_allow_html=True)

st.warning("""
### Not Medical Advice

The information provided by this Cardiovascular Disease Prediction Tool (the "Tool") is for general informational 
and educational purposes only. All information on the Tool is provided in good faith, however we make no 
representation or warranty of any kind, express or implied, regarding the accuracy, adequacy, validity, 
reliability, availability, or completeness of any information on the Tool.

### No Doctor-Patient Relationship

Use of this Tool does not create a doctor-patient relationship between you and the developers, operators, 
or any affiliated healthcare professionals. The Tool cannot and does not contain medical advice. The 
predictions and information are provided for general informational purposes only and are not a substitute 
for professional medical advice, diagnosis, or treatment.

### Consult Healthcare Professionals

**You should always consult with a qualified healthcare provider before:**
- Making any medical decisions
- Starting, stopping, or changing any medications
- Beginning any new health regimen or treatment
- Acting on any predictions or information from this Tool

**Never disregard professional medical advice or delay in seeking it because of something you have seen or 
read on this Tool.**
""")

# --------------------------------------------------
# Intended Use
# --------------------------------------------------
st.markdown('<div class="section-header">🎯 Intended Use</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.success("""
    ### ✅ This Tool IS Intended For:
    
    - **Educational purposes** - Learning about cardiovascular risk factors
    - **General awareness** - Understanding potential health risks
    - **Research interest** - Exploring machine learning in healthcare
    - **Informational use** - Getting a statistical risk estimation
    - **Motivation** - Encouraging healthy lifestyle discussions with your doctor
    - **Academic purposes** - Studying AI/ML applications in medicine
    """)

with col2:
    st.error("""
    ### ❌ This Tool is NOT For:
    
    - **Medical diagnosis** - Determining if you have cardiovascular disease
    - **Treatment decisions** - Deciding on medical treatments
    - **Emergency assessment** - Evaluating acute medical situations
    - **Replacing doctor visits** - Substituting professional medical care
    - **Self-medication** - Prescribing or adjusting medications
    - **Clinical decision-making** - Making healthcare decisions without professional input
    """)

# --------------------------------------------------
# Tool Limitations
# --------------------------------------------------
st.markdown('<div class="section-header">⚠️ Limitations of This Tool</div>', unsafe_allow_html=True)

st.markdown("""
### Understanding What This Tool Cannot Do

This prediction tool has inherent limitations that users must understand:

#### 1. Limited Scope
- Only considers 13 specific parameters
- Does not account for family medical history
- Cannot evaluate symptoms or physical presentation
- Does not consider medication use or existing treatments
- Lacks genetic or advanced biomarker information

#### 2. Statistical Nature
- Provides probability estimates, not definitive diagnoses
- Based on population-level data, not individual circumstances
- May not accurately represent all demographic groups
- Performance varies depending on data similarity

#### 3. No Clinical Context
- Cannot interpret medical symptoms
- Lacks complete medical history
- No physical examination capability
- Cannot account for acute changes in health status

#### 4. Potential for Error
- **False Positives**: May indicate high risk when none exists
- **False Negatives**: May indicate low risk despite actual cardiovascular disease
- Approximately 27% error rate (based on ~73% accuracy)

#### 5. Not Continuously Updated
- Model trained on historical data
- May not reflect latest medical research
- Does not adapt to individual user over time
- Requires retraining to incorporate new findings
""")

# --------------------------------------------------
# Data Privacy
# --------------------------------------------------
st.markdown('<div class="section-header">🔒 Data Privacy & Security</div>', unsafe_allow_html=True)

st.info("""
### How We Handle Your Information

**Data Processing:**
- All predictions are processed **locally** in your browser session
- No health information is stored on our servers
- No personal data is collected or retained
- Your inputs are not saved after you close the application

**No Registration Required:**
- No account creation necessary
- No email or personal information collected
- Anonymous usage

**Third-Party Sharing:**
- We do **NOT** share, sell, or distribute any user data
- No data is transmitted to third parties

**Limitations:**
- While we don't collect data, we cannot guarantee the security of information transmitted over the internet
- Users are responsible for maintaining the privacy of their own devices
""")

# --------------------------------------------------
# Accuracy & Reliability
# --------------------------------------------------
st.markdown('<div class="section-header">📊 Accuracy & Reliability</div>', unsafe_allow_html=True)

st.warning("""
### Model Performance Disclaimer

**Approximate Accuracy: ~73%**

This means:
- The model correctly predicts outcomes approximately 73% of the time
- There is approximately a 27% chance of an incorrect prediction
- Individual results may vary significantly from population averages

**Factors Affecting Accuracy:**
- Quality and completeness of input data
- Similarity to the training dataset population
- Individual biological variations
- Presence of unmeasured risk factors

**No Guarantees:**
We make **NO GUARANTEES** regarding:
- The accuracy of predictions for any individual user
- The reliability of risk assessments
- The applicability to specific populations or demographics
- The tool's performance in real-world clinical settings
""")

# --------------------------------------------------
# Liability Disclaimer
# --------------------------------------------------
st.markdown('<div class="section-header">⚖️ Limitation of Liability</div>', unsafe_allow_html=True)

st.markdown("""
<div class="disclaimer-box">

### Legal Liability

**To the fullest extent permitted by applicable law:**

The developers, operators, contributors, and affiliated parties of this Tool shall **NOT be liable** for any:

- Direct, indirect, incidental, or consequential damages
- Loss of data or profits
- Medical complications or health outcomes
- Decisions made based on Tool predictions
- Errors, omissions, or inaccuracies in predictions
- Interruptions or unavailability of the Tool
- Any other damages arising from use or inability to use the Tool

**Use at Your Own Risk:**

By using this Tool, you acknowledge and agree that:
- You use the Tool entirely at your own risk
- You will not rely solely on this Tool for medical decisions
- You will consult with healthcare professionals for medical matters
- The Tool is provided "AS IS" without any warranties

### No Warranties

This Tool is provided **WITHOUT WARRANTIES OF ANY KIND**, either express or implied, including but not limited to:
- Warranties of merchantability
- Fitness for a particular purpose
- Non-infringement
- Accuracy or reliability of predictions

</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Emergency Information
# --------------------------------------------------
st.markdown('<div class="section-header">🚨 Emergency Medical Situations</div>', unsafe_allow_html=True)

st.error("""
### When to Seek IMMEDIATE Medical Attention

**Call Emergency Services (911 or your local emergency number) if you experience:**

- 🫀 **Chest pain or pressure** - Especially if it lasts more than a few minutes or comes and goes
- 😰 **Shortness of breath** - Difficulty breathing or feeling like you can't get enough air
- 💪 **Arm, jaw, or back pain** - Especially on the left side
- 😵 **Sudden dizziness or lightheadedness**
- 😓 **Cold sweats, nausea, or vomiting** - Especially with other symptoms
- 🗣️ **Sudden confusion, trouble speaking, or understanding speech**
- 👁️ **Vision problems** - Sudden blurred or loss of vision
- 🦵 **Sudden numbness or weakness** - Especially on one side of the body
- 🤕 **Severe headache** - Sudden and severe with no known cause

**DO NOT:**
- Wait to see if symptoms go away
- Drive yourself to the hospital
- Rely on this Tool for emergency assessment

**DO:**
- Call emergency services immediately
- Take an aspirin if advised by emergency operator (unless allergic)
- Stay calm and wait for emergency responders
""")

# --------------------------------------------------
# Professional Consultation
# --------------------------------------------------
st.markdown('<div class="section-header">👨‍⚕️ Importance of Professional Consultation</div>', unsafe_allow_html=True)

st.success("""
### Schedule Regular Check-ups With Your Healthcare Provider

**Why Professional Care is Essential:**

✅ **Comprehensive Assessment**
- Complete medical history review
- Physical examination
- Advanced diagnostic testing (ECG, stress tests, imaging)
- Consideration of all risk factors

✅ **Personalized Treatment**
- Individualized risk assessment
- Customized prevention strategies
- Appropriate medication management
- Ongoing monitoring and adjustments

✅ **Expert Interpretation**
- Professional medical judgment
- Context-based decision making
- Integration of multiple data sources
- Up-to-date medical knowledge

✅ **Continuity of Care**
- Long-term health tracking
- Relationship-based care
- Coordinated specialist referrals
- Emergency care access

**Regular Screenings Recommended:**
- Annual physical examinations
- Blood pressure monitoring
- Cholesterol screening (every 4-6 years)
- Blood glucose testing
- Other tests as recommended by your doctor
""")

# --------------------------------------------------
# Updates & Changes
# --------------------------------------------------
st.markdown('<div class="section-header">🔄 Updates & Modifications</div>', unsafe_allow_html=True)

st.info("""
### Changes to This Disclaimer

We reserve the right to modify, update, or change this disclaimer at any time without prior notice. 
Changes will be effective immediately upon posting to this page.

**Your Responsibility:**
- Review this disclaimer periodically
- Understand that continued use constitutes acceptance of changes
- Contact us with questions about any modifications

**Model Updates:**
- The prediction model may be updated or improved over time
- Performance metrics may change with model updates
- We will strive to maintain or improve accuracy, but make no guarantees
""")

# --------------------------------------------------
# Age & Jurisdiction
# --------------------------------------------------
st.markdown('<div class="section-header">📍 Age Requirements & Jurisdiction</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### Age Requirements
    
    **Minimum Age: 18 years**
    
    This Tool is intended for use by adults aged 18 and over. If you are under 18:
    - Consult with a parent or guardian
    - Seek guidance from a healthcare provider
    - Do not use this Tool for medical decision-making
    
    **Parental Supervision:**
    Parents and guardians should supervise any use of this Tool by minors and ensure they understand its limitations.
    """)

with col2:
    st.markdown("""
    ### Jurisdiction
    
    **Applicable Law:**
    - This disclaimer is governed by applicable laws
    - May not comply with all international regulations
    - Users are responsible for compliance with local laws
    
    **International Use:**
    - Healthcare regulations vary by country
    - This Tool may not meet all regulatory requirements
    - Consult local healthcare authorities
    - Seek region-specific medical guidance
    """)

# --------------------------------------------------
# Contact & Support
# --------------------------------------------------
st.markdown('<div class="section-header">📧 Questions or Concerns</div>', unsafe_allow_html=True)

st.info("""
### Need More Information?

If you have questions about:
- **This Tool**: Review the "About Model" page for technical details
- **Heart Health**: Visit the "Health Tips" page for educational information
- **Your Health**: Consult with a qualified healthcare professional

### Medical Emergencies

For medical emergencies, **DO NOT** use this Tool or try to contact us. 
**Call emergency services immediately (911 or your local emergency number).**
""")

# --------------------------------------------------
# Acknowledgment
# --------------------------------------------------
st.markdown('<div class="section-header">✅ User Acknowledgment</div>', unsafe_allow_html=True)

st.markdown("""
<div class="disclaimer-box">

### By Using This Tool, You Acknowledge That:

1. ✅ You have read and understood this entire disclaimer
2. ✅ You understand this Tool is for educational and informational purposes only
3. ✅ You will not use this Tool as a substitute for professional medical advice
4. ✅ You will consult with healthcare professionals for medical decisions
5. ✅ You understand the limitations and potential inaccuracies of the Tool
6. ✅ You accept all risks associated with using the Tool
7. ✅ You will not hold the developers liable for any outcomes
8. ✅ You will seek immediate medical attention for emergencies
9. ✅ You understand no doctor-patient relationship is created
10. ✅ You agree to use the Tool responsibly and at your own risk

</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# Footer with Last Updated
# --------------------------------------------------
st.markdown("---")

current_date = datetime.now().strftime("%B %d, %Y")

st.markdown(f"""
<div class="legal-text" style="text-align: center; padding: 2rem 0;">
    <p><strong>Last Updated:</strong> {current_date}</p>
    <p style="margin-top: 1rem;">
        This disclaimer is an integral part of the Cardiovascular Disease Prediction Tool.<br>
        By using any part of this Tool, you agree to all terms outlined in this disclaimer.
    </p>
    <p style="margin-top: 1.5rem; font-size: 0.85rem;">
        <em>Remember: Your health is precious. Always prioritize professional medical care.</em>
    </p>
</div>
""", unsafe_allow_html=True)
