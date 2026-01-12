import streamlit as st
import pandas as pd

# --------------------------------------------------
# Page Config
# --------------------------------------------------
st.set_page_config(
    page_title="Health Tips - Cardio Prediction",
    page_icon="💚",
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
        background: linear-gradient(135deg, #00FFA3 0%, #00D9FF 100%);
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
        color: #00FFA3;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #00FFA3;
    }
    
    .tip-card {
        background: rgba(0, 255, 163, 0.1);
        border-left: 4px solid #00FFA3;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        transition: transform 0.3s ease;
    }
    
    .tip-card:hover {
        transform: translateX(5px);
        background: rgba(0, 255, 163, 0.15);
    }
    
    .warning-box {
        background: rgba(255, 68, 68, 0.1);
        border-left: 4px solid #FF4444;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .success-box {
        background: rgba(0, 255, 163, 0.1);
        border-left: 4px solid #00FFA3;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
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
st.markdown('<h1 class="main-title">💚 Cardiovascular Health Tips</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Evidence-Based Guidance for a Healthy Heart</p>', unsafe_allow_html=True)

st.markdown("---")

# --------------------------------------------------
# Quick Stats
# --------------------------------------------------
st.info("""
**💡 Did You Know?**

Cardiovascular diseases are the #1 cause of death globally, but **up to 80% of premature heart disease 
and strokes are preventable** through healthy lifestyle choices!
""")

# --------------------------------------------------
# Prevention Strategies
# --------------------------------------------------
st.markdown('<div class="section-header">🛡️ Prevention Strategies</div>', unsafe_allow_html=True)

tab1, tab2, tab3, tab4, tab5 = st.tabs(["🥗 Diet", "🏃 Exercise", "🌟 Lifestyle", "🧘 Stress", "💊 Medical"])

with tab1:
    st.markdown("### Heart-Healthy Eating")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### ✅ Foods to Include
        
        **Fruits & Vegetables**
        - 🥬 Leafy greens (spinach, kale)
        - 🍓 Berries (blueberries, strawberries)
        - 🥑 Avocados
        - 🍊 Citrus fruits
        - 🥕 Root vegetables
        
        **Whole Grains**
        - 🌾 Oatmeal
        - 🍚 Brown rice
        - 🍞 Whole grain bread
        - 🌰 Quinoa
        
        **Lean Proteins**
        - 🐟 Fatty fish (salmon, mackerel, sardines)
        - 🐔 Skinless poultry
        - 🥜 Nuts (almonds, walnuts)
        - 🫘 Legumes (beans, lentils)
        
        **Healthy Fats**
        - 🫒 Olive oil
        - 🥜 Nuts and seeds
        - 🐟 Omega-3 rich fish
        """)
    
    with col2:
        st.markdown("""
        #### ❌ Foods to Limit or Avoid
        
        **High Sodium Foods**
        - 🧂 Processed meats
        - 🍕 Fast food
        - 🥫 Canned soups
        - 🧈 Salty snacks
        
        **Saturated & Trans Fats**
        - 🍔 Red meat (limit intake)
        - 🧈 Butter and margarine
        - 🍰 Baked goods
        - 🍟 Fried foods
        
        **Added Sugars**
        - 🥤 Sugary drinks
        - 🍬 Candy and sweets
        - 🍰 Desserts
        - 🍪 Sweetened cereals
        
        **Excessive Alcohol**
        - 🍺 Limit to moderate amounts
        - Men: ≤2 drinks/day
        - Women: ≤1 drink/day
        """)
    
    st.markdown("---")
    st.success("""
    **🎯 Key Takeaway:** Follow the **Mediterranean Diet** or **DASH Diet** (Dietary Approaches to Stop Hypertension) 
    for proven cardiovascular benefits.
    """)

with tab2:
    st.markdown("### Physical Activity Guidelines")
    
    st.markdown("""
    Regular exercise is one of the most powerful tools for preventing heart disease and improving overall health.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### 🎯 Weekly Exercise Goals
        
        **Aerobic Exercise**
        - **Moderate intensity**: 150 minutes/week
          - Brisk walking
          - Swimming
          - Cycling
          - Dancing
        
        **OR**
        
        - **Vigorous intensity**: 75 minutes/week
          - Running
          - Fast cycling
          - Aerobic classes
          - Sports (basketball, soccer)
        
        **Strength Training**
        - **2+ days per week**
          - Weight lifting
          - Resistance bands
          - Bodyweight exercises
          - Yoga
        """)
    
    with col2:
        st.markdown("""
        #### 💡 Exercise Tips
        
        1. **Start Slowly**: If you're new, begin with 10-minute sessions
        
        2. **Find What You Enjoy**: You're more likely to stick with activities you like
        
        3. **Mix It Up**: Combine different types of exercise
        
        4. **Make It Social**: Exercise with friends or join a class
        
        5. **Track Progress**: Use a fitness app or journal
        
        6. **Listen to Your Body**: Rest when needed
        
        7. **Consult Your Doctor**: Especially if you have existing health conditions
        """)
    
    # Target Heart Rate Calculator
    st.markdown("---")
    st.markdown("#### 💓 Target Heart Rate Calculator")
    
    calc_col1, calc_col2 = st.columns(2)
    
    with calc_col1:
        calc_age = st.number_input("Your Age", min_value=18, max_value=100, value=40, key="calc_age")
        max_hr = 220 - calc_age
        moderate_min = int(max_hr * 0.50)
        moderate_max = int(max_hr * 0.70)
        vigorous_min = int(max_hr * 0.70)
        vigorous_max = int(max_hr * 0.85)
    
    with calc_col2:
        st.metric("Maximum Heart Rate", f"{max_hr} bpm")
        st.metric("Moderate Exercise Zone", f"{moderate_min}-{moderate_max} bpm")
        st.metric("Vigorous Exercise Zone", f"{vigorous_min}-{vigorous_max} bpm")

with tab3:
    st.markdown("### Healthy Lifestyle Habits")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### 🚭 Quit Smoking
        
        Smoking is the **#1 preventable risk factor** for heart disease.
        
        **Benefits of Quitting:**
        - Within 1 year: Heart attack risk drops by 50%
        - Within 2-5 years: Stroke risk returns to that of a non-smoker
        - Within 15 years: Risk of heart disease equals a non-smoker
        
        **Resources:**
        - Talk to your doctor about cessation programs
        - Consider nicotine replacement therapy
        - Join support groups
        - Use smoking cessation apps
        
        ---
        
        #### 😴 Get Quality Sleep
        
        **Aim for 7-9 hours per night**
        
        Poor sleep is linked to:
        - High blood pressure
        - Obesity
        - Diabetes
        - Heart disease
        
        **Sleep Tips:**
        - Maintain consistent sleep schedule
        - Create dark, quiet sleep environment
        - Limit screen time before bed
        - Avoid caffeine late in the day
        """)
    
    with col2:
        st.markdown("""
        #### ⚖️ Maintain Healthy Weight
        
        **BMI Reference Ranges:**
        - Underweight: < 18.5
        - Normal: 18.5 - 24.9
        - Overweight: 25.0 - 29.9
        - Obese: ≥ 30.0
        
        **Even small weight loss helps:**
        - 5-10% weight loss can significantly reduce cardiovascular risk
        
        ---
        
        #### 🩺 Regular Health Screenings
        
        **Monitor These Regularly:**
        
        📊 **Blood Pressure**
        - Check at least annually
        - More often if elevated
        - Target: < 120/80 mm Hg
        
        🩸 **Cholesterol**
        - Every 4-6 years (adults)
        - More often if at risk
        
        🍬 **Blood Sugar**
        - Every 3 years (adults 45+)
        - Earlier if risk factors present
        
        ⚖️ **Weight & BMI**
        - Monitor regularly at home
        """)

with tab4:
    st.markdown("### Stress Management")
    
    st.markdown("""
    Chronic stress can contribute to high blood pressure and heart disease. Managing stress is crucial for heart health.
    """)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        #### 🧘 Relaxation Techniques
        
        **Meditation**
        - 10-20 minutes daily
        - Reduces blood pressure
        - Lowers stress hormones
        
        **Deep Breathing**
        - 4-7-8 technique
        - Box breathing
        - Diaphragmatic breathing
        
        **Yoga**
        - Combines movement & mindfulness
        - Improves flexibility
        - Reduces stress
        """)
    
    with col2:
        st.markdown("""
        #### 😊 Mental Wellness
        
        **Social Connections**
        - Spend time with loved ones
        - Join community groups
        - Volunteer
        
        **Hobbies & Interests**
        - Engage in enjoyable activities
        - Learn new skills
        - Creative pursuits
        
        **Professional Help**
        - Therapy/counseling if needed
        - Support groups
        - Mental health resources
        """)
    
    with col3:
        st.markdown("""
        #### ⏰ Time Management
        
        **Work-Life Balance**
        - Set boundaries
        - Take regular breaks
        - Use vacation time
        
        **Prioritization**
        - Focus on important tasks
        - Delegate when possible
        - Say no to overcommitment
        
        **Relaxation Time**
        - Schedule downtime
        - Unplug from devices
        - Nature walks
        """)

with tab5:
    st.markdown("### Medical Management")
    
    st.warning("""
    **⚠️ Important:** Always consult with healthcare professionals before making changes to your medical regimen.
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### 💊 Medication Adherence
        
        If prescribed cardiovascular medications:
        
        - ✅ Take medications as directed
        - ✅ Don't skip doses
        - ✅ Don't stop without consulting your doctor
        - ✅ Understand side effects
        - ✅ Use pill organizers or reminders
        - ✅ Refill prescriptions on time
        
        **Common Cardiovascular Medications:**
        - Blood pressure medications
        - Cholesterol-lowering drugs (statins)
        - Blood thinners
        - Beta-blockers
        - ACE inhibitors
        """)
    
    with col2:
        st.markdown("""
        #### 👨‍⚕️ Regular Check-ups
        
        **Annual Physical Exam**
        - Comprehensive health assessment
        - Update medical history
        - Discuss concerns
        
        **Specialist Visits**
        - Cardiologist if at high risk
        - Endocrinologist for diabetes
        - Nutritionist for diet planning
        
        **Preventive Care**
        - Vaccinations (flu, pneumonia)
        - Age-appropriate screenings
        - Dental health (linked to heart health)
        """)

# --------------------------------------------------
# Blood Pressure & BMI Reference Tables
# --------------------------------------------------
st.markdown('<div class="section-header">📊 Reference Charts</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Blood Pressure Categories")
    
    bp_data = {
        "Category": ["Normal", "Elevated", "High BP Stage 1", "High BP Stage 2", "Hypertensive Crisis"],
        "Systolic (mm Hg)": ["< 120", "120-129", "130-139", "≥ 140", "≥ 180"],
        "Diastolic (mm Hg)": ["< 80", "< 80", "80-89", "≥ 90", "≥ 120"],
        "Action": [
            "Maintain healthy lifestyle",
            "Adopt healthier lifestyle",
            "Lifestyle changes + possible medication",
            "Lifestyle changes + medication",
            "Emergency medical attention!"
        ]
    }
    
    st.dataframe(pd.DataFrame(bp_data), use_container_width=True, hide_index=True)

with col2:
    st.markdown("### BMI Categories")
    
    bmi_data = {
        "Category": ["Underweight", "Normal Weight", "Overweight", "Obese Class I", "Obese Class II", "Obese Class III"],
        "BMI Range": ["< 18.5", "18.5 - 24.9", "25.0 - 29.9", "30.0 - 34.9", "35.0 - 39.9", "≥ 40.0"],
        "Health Risk": ["Increased", "Minimal", "Increased", "High", "Very High", "Extremely High"]
    }
    
    st.dataframe(pd.DataFrame(bmi_data), use_container_width=True, hide_index=True)

# --------------------------------------------------
# Warning Signs
# --------------------------------------------------
st.markdown('<div class="section-header">🚨 Warning Signs - When to Seek Help</div>', unsafe_allow_html=True)

st.error("""
### ⚠️ EMERGENCY - Call 911 Immediately If You Experience:

- **Chest Pain or Discomfort**: Pressure, squeezing, fullness, or pain in the center of your chest lasting more than a few minutes
- **Upper Body Pain**: Pain or discomfort in arms, back, neck, jaw, or stomach
- **Shortness of Breath**: With or without chest discomfort
- **Cold Sweat, Nausea, or Lightheadedness**
- **Sudden Severe Headache**: With no known cause
- **Sudden Numbness or Weakness**: Especially on one side of the body
- **Sudden Confusion or Trouble Speaking**
- **Sudden Vision Problems**: In one or both eyes

**Don't wait! Time is critical for heart attacks and strokes.**
""")

st.warning("""
### ⚠️ Schedule a Doctor's Appointment If You Notice:

- Persistent fatigue or weakness
- Unexplained weight gain or swelling in legs/ankles
- Irregular heartbeat or palpitations
- Dizziness or fainting
- Persistent cough or wheezing
- Decreased exercise tolerance
- Family history of early heart disease
""")

# --------------------------------------------------
# Daily Heart-Healthy Checklist
# --------------------------------------------------
st.markdown('<div class="section-header">✅ Daily Heart-Healthy Checklist</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    #### Morning
    - [ ] Healthy breakfast
    - [ ] Take medications
    - [ ] 10-minute walk/stretch
    - [ ] Hydrate (8oz water)
    """)

with col2:
    st.markdown("""
    #### Afternoon
    - [ ] Nutritious lunch
    - [ ] Move every hour
    - [ ] Stress break (5 min)
    - [ ] Healthy snack
    """)

with col3:
    st.markdown("""
    #### Evening
    - [ ] Balanced dinner
    - [ ] 30 min exercise
    - [ ] Relaxation time
    - [ ] 7-9 hours sleep goal
    """)

# --------------------------------------------------
# Resources
# --------------------------------------------------
st.markdown('<div class="section-header">🔗 Additional Resources</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### Reputable Organizations
    
    - 🏥 [American Heart Association](https://www.heart.org)
    - 🌍 [World Health Organization](https://www.who.int)
    - 🏛️ [CDC - Heart Disease](https://www.cdc.gov/heartdisease/)
    - 🔬 [National Heart, Lung, and Blood Institute](https://www.nhlbi.nih.gov)
    """)

with col2:
    st.markdown("""
    ### Mobile Apps & Tools
    
    - 📱 MyFitnessPal (nutrition tracking)
    - 🏃 Strava/MapMyRun (exercise tracking)
    - 🧘 Headspace/Calm (meditation)
    - 💓 Heart rate monitoring apps
    """)

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("---")
st.success("""
**Remember:** Small, consistent changes make a big difference! Start with one or two changes and gradually build healthier habits.

Your heart health is an investment in your future. Take care of it! 💚
""")

st.markdown("""
<div style="text-align: center; color: #808080; padding: 1rem 0;">
    <p><em>This information is for educational purposes only and does not replace professional medical advice.</em></p>
</div>
""", unsafe_allow_html=True)
