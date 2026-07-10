import streamlit as st


# ============================================================
# Rule-Based Prediction Functions
# ============================================================

def maternal_risk(mother):

    score = 0

    bmi = mother.get("bmi", 22)
    hb = mother.get("hemoglobin", 12)
    sys_bp = mother.get("systolic_bp", 120)
    sugar = mother.get("blood_sugar", 100)
    age = mother.get("age", 25)

    if bmi < 18.5:
        score += 2

    if hb < 11:
        score += 2

    if sys_bp >= 140:
        score += 2

    if sugar >= 140:
        score += 2

    if age >= 35:
        score += 1

    if score <= 2:
        return "Low"

    elif score <= 5:
        return "Moderate"

    else:
        return "High"


def anemia_risk(hb):

    if hb >= 11:
        return "Normal"

    elif hb >= 10:
        return "Mild"

    elif hb >= 7:
        return "Moderate"

    else:
        return "Severe"


def fetal_risk(fetal):

    score = 0

    weight = fetal.get("fetal_weight", 500)
    hr = fetal.get("heart_rate", 140)
    movement = fetal.get("fetal_movement", "Normal")

    if weight < 500:
        score += 2

    if hr < 110 or hr > 160:
        score += 2

    if movement == "Reduced":
        score += 2

    if movement == "Absent":
        score += 4

    if score <= 2:
        return "Low"

    elif score <= 5:
        return "Moderate"

    else:
        return "High"


def nutrition_status(score):

    if score >= 80:
        return "Good"

    elif score >= 60:
        return "Moderate"

    else:
        return "Poor"


# ============================================================
# Dashboard
# ============================================================

def show_prediction_dashboard():

    st.title("📊 Prediction Dashboard")

    mother = st.session_state.get("mother_data", {})
    fetal = st.session_state.get("fetal_data", {})
    nutrition = st.session_state.get("nutrition_data", {})

    if not mother:

        st.warning("Please complete Mother Information.")
        return

    if not fetal:

        st.warning("Please complete Fetal Information.")
        return

    if not nutrition:

        st.warning("Please complete Nutrition Assessment.")
        return

    st.success("All patient information has been loaded successfully.")

    st.divider()

    # =========================================================

    maternal = maternal_risk(mother)

    anemia = anemia_risk(mother["hemoglobin"])

    fetal_health = fetal_risk(fetal)

    nutrition_result = nutrition_status(
        nutrition["nutrition_score"]
    )

    # =========================================================
    # Metrics
    # =========================================================

    st.subheader("Overall Health Summary")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "BMI",
            mother["bmi"]
        )

    with c2:
        st.metric(
            "Nutrition Score",
            nutrition["nutrition_score"]
        )

    with c3:
        st.metric(
            "Hemoglobin",
            mother["hemoglobin"]
        )

    with c4:
        st.metric(
            "Fetal Weight (g)",
            fetal["fetal_weight"]
        )

    st.divider()

    # =========================================================
    # Prediction Results
    # =========================================================

    st.subheader("Prediction Results")

    col1, col2 = st.columns(2)

    with col1:

        st.info(f"### 👩 Maternal Risk : {maternal}")

        st.info(f"### 🩸 Anemia Status : {anemia}")

        st.info(f"### 🥗 Nutrition : {nutrition_result}")

    with col2:

        st.info(f"### 👶 Fetal Risk : {fetal_health}")

        st.info(
            f"### ❤️ Fetal Heart Rate : {fetal['heart_rate']} bpm"
        )

        st.info(
            f"### 🤰 Pregnancy Week : {mother['gestation_week']}"
        )

    st.divider()

    # =========================================================
    # Risk Indicator
    # =========================================================

    st.subheader("Risk Indicator")

    if maternal == "High" or fetal_health == "High":

        st.error("🔴 HIGH RISK PREGNANCY")

    elif maternal == "Moderate" or fetal_health == "Moderate":

        st.warning("🟠 MODERATE RISK PREGNANCY")

    else:

        st.success("🟢 LOW RISK PREGNANCY")

    st.divider()

    # =========================================================
    # Recommendations
    # =========================================================

    st.subheader("AI Recommendations")

    recommendations = []

    if mother["hemoglobin"] < 11:
        recommendations.append(
            "Increase iron-rich foods and continue iron supplementation."
        )

    if mother["bmi"] < 18.5:
        recommendations.append(
            "Increase calorie and protein intake."
        )

    if mother["systolic_bp"] >= 140:
        recommendations.append(
            "Monitor blood pressure regularly and consult an obstetrician."
        )

    if fetal["heart_rate"] < 110 or fetal["heart_rate"] > 160:
        recommendations.append(
            "Immediate fetal monitoring is recommended."
        )

    if nutrition["nutrition_score"] < 60:
        recommendations.append(
            "Improve dietary diversity and hydration."
        )

    if len(recommendations) == 0:

        st.success(
            "Mother and fetus appear healthy. Continue routine antenatal care."
        )

    else:

        for item in recommendations:

            st.write("✅", item)

    st.divider()

    # =========================================================
    # Patient Summary
    # =========================================================

    with st.expander("Patient Summary"):

        st.write("### Mother")

        st.json(mother)

        st.write("### Fetus")

        st.json(fetal)

        st.write("### Nutrition")

        st.json(nutrition)

    # =========================================================
    # Save Prediction
    # =========================================================

    st.session_state["prediction"] = {

        "maternal_risk": maternal,

        "anemia": anemia,

        "nutrition": nutrition_result,

        "fetal_risk": fetal_health

    }

    st.success("Prediction completed successfully.")