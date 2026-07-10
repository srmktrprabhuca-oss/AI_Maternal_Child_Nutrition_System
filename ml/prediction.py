"""
===========================================================
AI-Enabled Maternal & Child Nutrition System
Prediction Module (Rule-Based Demo)
===========================================================
"""


# ===========================================================
# BMI
# ===========================================================

def calculate_bmi(height_cm, weight_kg):
    """
    Calculate Body Mass Index
    """

    if height_cm <= 0:
        return 0

    height_m = height_cm / 100

    bmi = weight_kg / (height_m ** 2)

    return round(bmi, 2)


# ===========================================================
# BMI Category
# ===========================================================

def bmi_category(bmi):

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal"

    elif bmi < 30:
        return "Overweight"

    else:
        return "Obese"


# ===========================================================
# Nutrition Score
# ===========================================================

def nutrition_score(data):

    score = 100

    if data.get("calories", 2200) < 1800:
        score -= 20

    if data.get("protein", 75) < 60:
        score -= 20

    if data.get("water", 3) < 2:
        score -= 10

    if data.get("fruits", 2) < 2:
        score -= 10

    if data.get("vegetables", 3) < 2:
        score -= 10

    if data.get("iron", "Yes") == "No":
        score -= 15

    if data.get("fast_food", "No") == "Yes":
        score -= 15

    return max(score, 0)


# ===========================================================
# Nutrition Status
# ===========================================================

def nutrition_status(score):

    if score >= 80:
        return "Good"

    elif score >= 60:
        return "Moderate"

    else:
        return "Poor"


# ===========================================================
# Anemia
# ===========================================================

def anemia_status(hemoglobin):

    if hemoglobin >= 11:
        return "Normal"

    elif hemoglobin >= 10:
        return "Mild"

    elif hemoglobin >= 7:
        return "Moderate"

    else:
        return "Severe"


# ===========================================================
# Maternal Risk
# ===========================================================

def maternal_risk(data):

    score = 0

    bmi = data.get("bmi", 22)

    hb = data.get("hemoglobin", 12)

    bp = data.get("systolic_bp", 120)

    sugar = data.get("blood_sugar", 100)

    age = data.get("age", 25)

    if bmi < 18.5:
        score += 2

    if hb < 11:
        score += 2

    if bp >= 140:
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


# ===========================================================
# Fetal Risk
# ===========================================================

def fetal_risk(data):

    score = 0

    weight = data.get("fetal_weight", 1000)

    heart_rate = data.get("heart_rate", 140)

    movement = data.get("fetal_movement", "Normal")

    growth = data.get("growth", "Normal")

    if weight < 500:
        score += 2

    if heart_rate < 110 or heart_rate > 160:
        score += 2

    if movement == "Reduced":
        score += 2

    elif movement == "Absent":
        score += 4

    if growth != "Normal":
        score += 2

    if score <= 2:
        return "Low"

    elif score <= 5:
        return "Moderate"

    else:
        return "High"


# ===========================================================
# Pregnancy Risk
# ===========================================================

def overall_risk(maternal, fetal):

    if maternal == "High" or fetal == "High":
        return "High"

    elif maternal == "Moderate" or fetal == "Moderate":
        return "Moderate"

    return "Low"


# ===========================================================
# Recommendation Engine
# ===========================================================

def recommendations(mother, fetal, nutrition):

    advice = []

    if mother.get("hemoglobin", 12) < 11:
        advice.append(
            "Increase iron-rich foods such as spinach, dates, legumes, and continue iron supplementation."
        )

    if mother.get("bmi", 22) < 18.5:
        advice.append(
            "Increase calorie and protein intake to support healthy maternal weight gain."
        )

    if mother.get("systolic_bp", 120) >= 140:
        advice.append(
            "Monitor blood pressure regularly and seek medical evaluation."
        )

    if mother.get("blood_sugar", 100) >= 140:
        advice.append(
            "Reduce refined sugar intake and monitor blood glucose."
        )

    if fetal.get("heart_rate", 140) < 110 or fetal.get("heart_rate", 140) > 160:
        advice.append(
            "Arrange additional fetal monitoring due to an abnormal fetal heart rate."
        )

    if fetal.get("fetal_movement", "Normal") != "Normal":
        advice.append(
            "Monitor fetal movement closely and contact your healthcare provider if movements decrease further."
        )

    if nutrition.get("nutrition_score", 100) < 60:
        advice.append(
            "Improve dietary diversity and maintain adequate hydration."
        )

    if not advice:
        advice.append(
            "Mother and fetus appear stable. Continue routine antenatal care and maintain a balanced diet."
        )

    return advice


# ===========================================================
# Complete Prediction Pipeline
# ===========================================================

def predict(mother_data, fetal_data, nutrition_data):

    nutrition = nutrition_score(nutrition_data)

    result = {

        "BMI": mother_data.get("bmi", 0),

        "BMI Category": bmi_category(
            mother_data.get("bmi", 0)
        ),

        "Nutrition Score": nutrition,

        "Nutrition Status": nutrition_status(nutrition),

        "Anemia Status": anemia_status(
            mother_data.get("hemoglobin", 12)
        ),

        "Maternal Risk": maternal_risk(
            mother_data
        ),

        "Fetal Risk": fetal_risk(
            fetal_data
        )

    }

    result["Overall Risk"] = overall_risk(
        result["Maternal Risk"],
        result["Fetal Risk"]
    )

    result["Recommendations"] = recommendations(
        mother_data,
        fetal_data,
        nutrition_data
    )

    return result