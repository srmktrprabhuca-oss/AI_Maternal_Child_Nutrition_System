import streamlit as st


def calculate_bmi(height_cm, weight_kg):
    """Calculate BMI"""
    if height_cm > 0:
        height_m = height_cm / 100
        return round(weight_kg / (height_m ** 2), 2)
    return 0.0


def show_maternal_information():

    st.title("👩 Maternal Information")

    st.write("Enter the mother's demographic, pregnancy, medical, and laboratory information.")

    st.divider()

    # ==========================================================
    # Personal Information
    # ==========================================================

    st.subheader("👤 Personal Information")

    col1, col2 = st.columns(2)

    with col1:
        mother_name = st.text_input("Mother Name")
        age = st.number_input("Age", 15, 50, 25)

        height = st.number_input(
            "Height (cm)",
            min_value=100.0,
            max_value=220.0,
            value=160.0
        )

        weight = st.number_input(
            "Weight (kg)",
            min_value=30.0,
            max_value=150.0,
            value=60.0
        )

    with col2:
        blood_group = st.selectbox(
            "Blood Group",
            ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
        )

        occupation = st.selectbox(
            "Occupation",
            [
                "Housewife",
                "Farmer",
                "Labourer",
                "Employee",
                "Business",
                "Other"
            ]
        )

        education = st.selectbox(
            "Education",
            [
                "No Formal Education",
                "Primary",
                "Secondary",
                "Higher Secondary",
                "Graduate",
                "Postgraduate"
            ]
        )

        district = st.text_input("District", "Chengalpattu")

    bmi = calculate_bmi(height, weight)

    st.success(f"Calculated BMI : **{bmi} kg/m²**")

    st.divider()

    # ==========================================================
    # Pregnancy Details
    # ==========================================================

    st.subheader("🤰 Pregnancy Information")

    col1, col2 = st.columns(2)

    with col1:
        gestation_week = st.slider(
            "Gestational Week",
            1,
            40,
            20
        )

        gravida = st.number_input(
            "Gravida",
            1,
            10,
            1
        )

        parity = st.number_input(
            "Parity",
            0,
            10,
            0
        )

        anc_visits = st.number_input(
            "ANC Visits",
            0,
            20,
            2
        )

    with col2:

        previous_miscarriage = st.radio(
            "Previous Miscarriage",
            ["No", "Yes"]
        )

        twin_pregnancy = st.radio(
            "Twin Pregnancy",
            ["No", "Yes"]
        )

        iron_tablets = st.radio(
            "Iron Tablets",
            ["Yes", "No"]
        )

        folic_acid = st.radio(
            "Folic Acid",
            ["Yes", "No"]
        )

    st.divider()

    # ==========================================================
    # Medical History
    # ==========================================================

    st.subheader("🩺 Medical History")

    col1, col2 = st.columns(2)

    with col1:

        diabetes = st.radio(
            "Diabetes",
            ["No", "Yes"]
        )

        hypertension = st.radio(
            "Hypertension",
            ["No", "Yes"]
        )

        thyroid = st.radio(
            "Thyroid Disorder",
            ["No", "Yes"]
        )

    with col2:

        smoking = st.radio(
            "Smoking",
            ["No", "Yes"]
        )

        alcohol = st.radio(
            "Alcohol",
            ["No", "Yes"]
        )

        family_history = st.radio(
            "Family History of Pregnancy Complications",
            ["No", "Yes"]
        )

    st.divider()

    # ==========================================================
    # Laboratory Results
    # ==========================================================

    st.subheader("🧪 Laboratory Results")

    col1, col2 = st.columns(2)

    with col1:

        hemoglobin = st.number_input(
            "Hemoglobin (g/dL)",
            5.0,
            20.0,
            11.5
        )

        systolic_bp = st.number_input(
            "Systolic BP",
            70,
            220,
            120
        )

        diastolic_bp = st.number_input(
            "Diastolic BP",
            40,
            140,
            80
        )

    with col2:

        blood_sugar = st.number_input(
            "Blood Sugar (mg/dL)",
            50,
            400,
            100
        )

        urine_protein = st.selectbox(
            "Urine Protein",
            ["Negative", "Trace", "+1", "+2", "+3"]
        )

    st.divider()

    # ==========================================================
    # Save Data
    # ==========================================================

    if st.button("💾 Save Maternal Information", use_container_width=True):

        st.session_state["mother_data"] = {

            "name": mother_name,
            "age": age,
            "height": height,
            "weight": weight,
            "bmi": bmi,
            "blood_group": blood_group,
            "occupation": occupation,
            "education": education,
            "district": district,

            "gestation_week": gestation_week,
            "gravida": gravida,
            "parity": parity,
            "anc_visits": anc_visits,
            "previous_miscarriage": previous_miscarriage,
            "twin_pregnancy": twin_pregnancy,
            "iron_tablets": iron_tablets,
            "folic_acid": folic_acid,

            "diabetes": diabetes,
            "hypertension": hypertension,
            "thyroid": thyroid,
            "smoking": smoking,
            "alcohol": alcohol,
            "family_history": family_history,

            "hemoglobin": hemoglobin,
            "systolic_bp": systolic_bp,
            "diastolic_bp": diastolic_bp,
            "blood_sugar": blood_sugar,
            "urine_protein": urine_protein
        }

        st.success("✅ Maternal information saved successfully.")

    # ==========================================================
    # Preview
    # ==========================================================

    if st.session_state.get("mother_data"):

        with st.expander("📋 Preview Saved Information"):

            st.json(st.session_state["mother_data"])