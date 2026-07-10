import streamlit as st
from datetime import datetime


def generate_report():

    mother = st.session_state.get("mother_data", {})
    fetal = st.session_state.get("fetal_data", {})
    nutrition = st.session_state.get("nutrition_data", {})
    prediction = st.session_state.get("prediction", {})
    ai_response = st.session_state.get("ai_response", "")

    report = f"""
==========================================================
AI-Enabled Maternal & Child Nutrition Risk Assessment
==========================================================

Report Date : {datetime.now().strftime("%d-%m-%Y %H:%M")}

----------------------------------------------------------
MOTHER INFORMATION
----------------------------------------------------------

Name                : {mother.get('name','')}
Age                 : {mother.get('age','')}
Height              : {mother.get('height','')} cm
Weight              : {mother.get('weight','')} kg
BMI                 : {mother.get('bmi','')}

Blood Group         : {mother.get('blood_group','')}
Education           : {mother.get('education','')}
Occupation          : {mother.get('occupation','')}

Pregnancy Week      : {mother.get('gestation_week','')}
ANC Visits          : {mother.get('anc_visits','')}

Hemoglobin          : {mother.get('hemoglobin','')} g/dL
Blood Pressure      : {mother.get('systolic_bp','')}/{mother.get('diastolic_bp','')} mmHg
Blood Sugar         : {mother.get('blood_sugar','')} mg/dL

----------------------------------------------------------
FETAL INFORMATION
----------------------------------------------------------

Gestational Age     : {fetal.get('gestational_age','')} weeks
Fetal Weight        : {fetal.get('fetal_weight','')} g
Heart Rate          : {fetal.get('heart_rate','')} bpm
Head Circumference  : {fetal.get('head_circumference','')} mm
Abdominal Circ.     : {fetal.get('abdominal_circumference','')} mm
Femur Length        : {fetal.get('femur_length','')} mm

Placenta Position   : {fetal.get('placenta_position','')}
Movement            : {fetal.get('fetal_movement','')}
Growth              : {fetal.get('growth','')}

----------------------------------------------------------
NUTRITION ASSESSMENT
----------------------------------------------------------

Calories            : {nutrition.get('calories','')} kcal
Protein             : {nutrition.get('protein','')} g/day
Water Intake        : {nutrition.get('water','')} L/day

Fruits              : {nutrition.get('fruits','')}
Vegetables          : {nutrition.get('vegetables','')}

Nutrition Score     : {nutrition.get('nutrition_score','')}/100

----------------------------------------------------------
PREDICTION RESULTS
----------------------------------------------------------

Maternal Risk       : {prediction.get('maternal_risk','')}
Fetal Risk          : {prediction.get('fetal_risk','')}
Anemia Status       : {prediction.get('anemia','')}
Nutrition Status    : {prediction.get('nutrition','')}

----------------------------------------------------------
AI CONSULTATION
----------------------------------------------------------

{ai_response}

==========================================================
End of Report
==========================================================
"""

    return report


def show_report_page():

    st.title("📄 Final Report")

    st.write("Summary of maternal, fetal and nutrition assessment.")

    st.divider()

    if "prediction" not in st.session_state:

        st.warning("Please complete the Prediction Dashboard first.")

        return

    report = generate_report()

    st.subheader("📋 Report Preview")

    st.text(report)

    st.divider()

    st.download_button(
        label="⬇ Download Report (.txt)",
        data=report,
        file_name="Maternal_Child_Report.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.success("Report generated successfully.")

    st.info(
        "Future Version: Export as PDF with charts, AI recommendations, "
        "hospital logo, and doctor signature."
    )