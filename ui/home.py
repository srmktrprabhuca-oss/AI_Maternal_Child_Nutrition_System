import streamlit as st


def show_home():

    st.title("🏥 AI-Enabled Maternal & Child Nutrition Risk Assessment System")

    st.markdown("""
    ### Growth Monitoring and Community Intervention System
    This application helps healthcare professionals assess maternal and fetal
    health risks using AI-assisted analysis and prediction.
    """)

    st.divider()

    # -------------------------------
    # Project Overview
    # -------------------------------

    st.subheader("📌 Project Overview")

    st.write("""
    This demo system is designed to support healthcare workers in collecting
    maternal and fetal health information, performing nutrition assessment,
    predicting health risks, and generating AI-assisted recommendations.
    """)

    # -------------------------------
    # Features
    # -------------------------------

    st.subheader("✨ Key Features")

    col1, col2 = st.columns(2)

    with col1:
        st.success("✔ Maternal Information")
        st.success("✔ Fetal Information")
        st.success("✔ Nutrition Assessment")
        st.success("✔ BMI Calculation")
        st.success("✔ Nutrition Score")

    with col2:
        st.success("✔ Risk Prediction")
        st.success("✔ AI Consultation")
        st.success("✔ Report Generation")
        st.success("✔ Data Visualization")
        st.success("✔ Download Summary")

    st.divider()

    # -------------------------------
    # Workflow
    # -------------------------------

    st.subheader("🔄 System Workflow")

    workflow = """
    Mother Information
            ↓
    Fetal Information
            ↓
    Nutrition Assessment
            ↓
    Risk Prediction
            ↓
    AI Consultation
            ↓
    Final Report
    """

    st.code(workflow)

    st.divider()

    

    # -------------------------------
    # Health Parameters
    # -------------------------------

    st.subheader("📊 Health Parameters")

    left, right = st.columns(2)

    with left:
        st.info("""
### Mother

- Age
- Height
- Weight
- BMI
- Hemoglobin
- Blood Pressure
- Pregnancy Week
- Diabetes
- Hypertension
- ANC Visits
""")

    with right:
        st.info("""
### Baby (Fetus)

- Fetal Weight
- Heart Rate
- Head Circumference
- Abdominal Circumference
- Femur Length
- Placenta Position
- Fetal Movement
""")

    st.divider()

    # -------------------------------
    # Objectives
    # -------------------------------

    st.subheader("🎯 Objectives")

    st.write("""
    - Identify maternal nutritional risk
    - Detect anemia risk
    - Monitor fetal growth
    - Predict pregnancy complications
    - Provide AI-assisted recommendations
    - Generate health reports
    """)

    st.divider()

    # -------------------------------
    # Quick Start
    # -------------------------------

    st.subheader("🚀 Quick Start")

    st.info("""
1. Open **Mother Information**
2. Enter maternal details
3. Fill **Fetal Information**
4. Complete **Nutrition Assessment**
5. Open **Prediction Dashboard**
6. Ask questions in **AI Consultation**
7. Generate the **Final Report**
""")

    st.divider()

    # -------------------------------
    # Footer
    # -------------------------------

    st.success("✅ Demo Version 1.0 Ready")

    st.caption(
        "AI-Enabled Maternal & Child Nutrition Risk Assessment System | Streamlit Demo"
    )