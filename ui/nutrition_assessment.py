import streamlit as st


def calculate_nutrition_score(
    calories,
    protein,
    water,
    fruits,
    vegetables,
    iron,
    fast_food
):
    """
    Simple rule-based nutrition score (0-100)
    """

    score = 100

    if calories < 1800:
        score -= 20

    if protein < 60:
        score -= 20

    if water < 2:
        score -= 10

    if fruits < 2:
        score -= 10

    if vegetables < 2:
        score -= 10

    if iron == "No":
        score -= 15

    if fast_food == "Yes":
        score -= 15

    return max(score, 0)


def show_nutrition_assessment():

    st.title("🥗 Nutrition Assessment")

    st.write(
        "Enter the mother's daily dietary and lifestyle information."
    )

    st.divider()

    # =====================================================
    # Daily Nutrition
    # =====================================================

    st.subheader("🍽 Daily Nutrition")

    col1, col2 = st.columns(2)

    with col1:

        calories = st.number_input(
            "Daily Calories (kcal)",
            1000,
            5000,
            2200
        )

        protein = st.number_input(
            "Protein Intake (g/day)",
            0,
            200,
            75
        )

        water = st.number_input(
            "Water Intake (Litres/day)",
            0.0,
            10.0,
            3.0
        )

        milk = st.number_input(
            "Milk (Glasses/day)",
            0,
            10,
            2
        )

    with col2:

        fruits = st.number_input(
            "Fruit Servings/day",
            0,
            10,
            2
        )

        vegetables = st.number_input(
            "Vegetable Servings/day",
            0,
            10,
            3
        )

        eggs = st.number_input(
            "Eggs/week",
            0,
            30,
            5
        )

        meat = st.number_input(
            "Meat/Fish Servings/week",
            0,
            20,
            3
        )

    st.divider()

    # =====================================================
    # Supplements
    # =====================================================

    st.subheader("💊 Supplements")

    col1, col2 = st.columns(2)

    with col1:

        iron = st.radio(
            "Iron Supplement",
            ["Yes", "No"]
        )

        calcium = st.radio(
            "Calcium Supplement",
            ["Yes", "No"]
        )

    with col2:

        folic_acid = st.radio(
            "Folic Acid",
            ["Yes", "No"]
        )

        vitamin_d = st.radio(
            "Vitamin D",
            ["Yes", "No"]
        )

    st.divider()

    # =====================================================
    # Lifestyle
    # =====================================================

    st.subheader("🚶 Lifestyle")

    col1, col2 = st.columns(2)

    with col1:

        physical_activity = st.selectbox(
            "Physical Activity",
            [
                "Low",
                "Moderate",
                "High"
            ]
        )

        sleep = st.slider(
            "Sleep (Hours/day)",
            3,
            12,
            8
        )

    with col2:

        fast_food = st.radio(
            "Fast Food Consumption",
            ["No", "Yes"]
        )

        smoking = st.radio(
            "Smoking",
            ["No", "Yes"]
        )

    st.divider()

    # =====================================================
    # Nutrition Score
    # =====================================================

    nutrition_score = calculate_nutrition_score(
        calories,
        protein,
        water,
        fruits,
        vegetables,
        iron,
        fast_food
    )

    st.metric(
        "Nutrition Score",
        f"{nutrition_score}/100"
    )

    if nutrition_score >= 80:
        st.success("Excellent Nutritional Status")

    elif nutrition_score >= 60:
        st.warning("Moderate Nutritional Status")

    else:
        st.error("Poor Nutritional Status")

    st.divider()

    # =====================================================
    # Save Information
    # =====================================================

    if st.button(
        "💾 Save Nutrition Information",
        use_container_width=True
    ):

        st.session_state["nutrition_data"] = {

            "calories": calories,

            "protein": protein,

            "water": water,

            "milk": milk,

            "fruits": fruits,

            "vegetables": vegetables,

            "eggs": eggs,

            "meat": meat,

            "iron": iron,

            "calcium": calcium,

            "folic_acid": folic_acid,

            "vitamin_d": vitamin_d,

            "physical_activity": physical_activity,

            "sleep": sleep,

            "fast_food": fast_food,

            "smoking": smoking,

            "nutrition_score": nutrition_score

        }

        st.success("✅ Nutrition information saved successfully.")

    # =====================================================
    # Preview
    # =====================================================

    if st.session_state.get("nutrition_data"):

        with st.expander("📋 Preview Saved Information"):

            st.json(st.session_state["nutrition_data"])