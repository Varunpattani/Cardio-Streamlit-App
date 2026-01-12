# ❤️ Cardiovascular Disease Prediction App

A modern, AI-powered Streamlit prediction application that assesses cardiovascular disease risk using clinical parameters. This tool features a premium "Glassmorphism" UI, interactive visualizations, and comprehensive health guidance.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.7+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit_learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)

## ✨ Features

- **🛡️ Custom Navigation System**: Seamless top-bar navigation across all pages (`Home`, `About Model`, `Health Tips`, `Disclaimer`).
- **🤖 AI-Powered Analysis**: Utilizes a pre-trained **Gradient Boosting Classifier** for accurate risk estimation.
- **🎨 Premium UI Design**: Features a modern dark theme with Glassmorphism effects, animated cards, and responsive layouts.
- **📊 Interactive Visualizations**:
  - Dynamic **Risk Gauge** (Plotly)
  - BMI and Blood Pressure metrics
  - Real-time calculations
- **📚 Educational Content**:
  - Detailed model explanation
  - Evidence-based health tips (Diet, Exercise, Stress Management)
  - Comprehensive medical disclaimer

## 📂 Project Structure

```
streamlit app/
├── .streamlit/
│   └── config.toml          # Custom theme & navigation settings
├── pages/
│   ├── 1_📊_About_Model.py  # Model details & performance metrics
│   ├── 2_💚_Health_Tips.py  # Health advice & guidelines
│   └── 3_⚖️_Disclaimer.py   # Legal & medical disclaimers
├── app.py                   # Main application entry point (Prediction)
├── cardio_model.pkl         # Trained Machine Learning model
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

## 🚀 Installation & Setup

1.  **Clone the repository** (if applicable) or navigate to the project directory:
    ```bash
    cd "d:\mldl\PROJ\streamlit app"
    ```

2.  **Create a virtual environment** (recommended):
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## ⚡ Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

The app will automatically open in your default browser at `http://localhost:8501`.

## 🧠 Model Information

The application uses a **Gradient Boosting Classifier** trained on a dataset of over 70,000 patient records.
- **Input Features**: Age, Gender, Height, Weight, Systolic/Diastolic BP, Cholesterol, Glucose, Smoking, Alcohol, Physical Activity.
- **Accuracy**: ~73% on test data.

## ⚖️ Disclaimer

This tool is for **educational and informational purposes only**. It is **NOT** a certified medical device and should not be used for self-diagnosis or treatment. Always consult with a qualified healthcare professional for medical concerns.
