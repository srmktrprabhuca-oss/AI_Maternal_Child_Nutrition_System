import streamlit as st


def show_fetal_information():

    st.title("👶 Fetal Information")

    st.write(
        "Enter the fetal ultrasound and health information."
    )

    st.divider()

    # ======================================================
    # Ultrasound Information
    # ======================================================

    st.subheader("🩻 Ultrasound Information")

    col1, col2 = st.columns(2)

    with col1:

        gestational_age = st.number_input(
            "Gestational Age (Weeks)",
            min_value=1,
            max_value=40,
            value=20
        )

        fetal_weight = st.number_input(
            "Estimated Fetal Weight (grams)",
            min_value=100,
            max_value=5000,
            value=500
        )

        fetal_heart_rate = st.number_input(
            "Fetal Heart Rate (bpm)",
            min_value=80,
            max_value=220,
            value=140
        )

        head_circumference = st.number_input(
            "Head Circumference (mm)",
            min_value=50,
            max_value=400,
            value=180
        )

    with col2:

        abdominal_circumference = st.number_input(
            "Abdominal Circumference (mm)",
            min_value=50,
            max_value=400,
            value=160
        )

        femur_length = st.number_input(
            "Femur Length (mm)",
            min_value=10,
            max_value=100,
            value=35
        )

        amniotic_fluid = st.number_input(
            "Amniotic Fluid Index (AFI)",
            min_value=1.0,
            max_value=40.0,
            value=12.0
        )

        placenta_position = st.selectbox(
            "Placenta Position",
            [
                "Anterior",
                "Posterior",
                "Fundal",
                "Lateral",
                "Low Lying"
            ]
        )

    st.divider()

    # ======================================================
    # Fetal Health
    # ======================================================

    st.subheader("❤️ Fetal Health")

    col1, col2 = st.columns(2)

    with col1:

        fetal_movement = st.selectbox(
            "Fetal Movement",
            [
                "Normal",
                "Reduced",
                "Absent"
            ]
        )

        fetal_presentation = st.selectbox(
            "Presentation",
            [
                "Cephalic",
                "Breech",
                "Transverse",
                "Oblique"
            ]
        )

        fetal_gender = st.selectbox(
            "Gender (Optional)",
            [
                "Unknown",
                "Male",
                "Female"
            ]
        )

    with col2:

        congenital_anomaly = st.radio(
            "Congenital Anomaly",
            [
                "No",
                "Yes"
            ]
        )

        multiple_pregnancy = st.radio(
            "Multiple Pregnancy",
            [
                "Single",
                "Twin",
                "Triplet"
            ]
        )

        fetal_growth = st.selectbox(
            "Fetal Growth",
            [
                "Normal",
                "Small for Gestational Age (SGA)",
                "Large for Gestational Age (LGA)"
            ]
        )

    st.divider()

    # ======================================================
    # Save Information
    # ======================================================

    if st.button(
        "💾 Save Fetal Information",
        use_container_width=True
    ):

        st.session_state["fetal_data"] = {

            "gestational_age": gestational_age,

            "fetal_weight": fetal_weight,

            "heart_rate": fetal_heart_rate,

            "head_circumference": head_circumference,

            "abdominal_circumference": abdominal_circumference,

            "femur_length": femur_length,

            "amniotic_fluid": amniotic_fluid,

            "placenta_position": placenta_position,

            "fetal_movement": fetal_movement,

            "presentation": fetal_presentation,

            "gender": fetal_gender,

            "congenital_anomaly": congenital_anomaly,

            "multiple_pregnancy": multiple_pregnancy,

            "growth": fetal_growth

        }

        st.success("✅ Fetal information saved successfully.")

    # ======================================================
    # Preview
    # ======================================================

    if st.session_state.get("fetal_data"):

        with st.expander("📋 Preview Saved Information"):

            st.json(st.session_state["fetal_data"])