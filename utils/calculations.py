"""
===========================================================
AI-Enabled Maternal & Child Nutrition System
Utility Calculations
===========================================================
"""

# ==========================================================
# BMI
# ==========================================================

def calculate_bmi(height_cm, weight_kg):
    """
    Calculate Body Mass Index (BMI)

    Parameters
    ----------
    height_cm : float
    weight_kg : float

    Returns
    -------
    float
    """

    if height_cm <= 0:
        return 0.0

    height_m = height_cm / 100

    bmi = weight_kg / (height_m ** 2)

    return round(bmi, 2)


# ==========================================================
# BMI Category
# ==========================================================

def bmi_category(bmi):

    if bmi < 18.5:
        return "Underweight"

    elif bmi < 25:
        return "Normal"

    elif bmi < 30:
        return "Overweight"

    return "Obese"


# ==========================================================
# Blood Pressure Category
# ==========================================================

def blood_pressure_category(sys_bp, dia_bp):

    if sys_bp < 120 and dia_bp < 80:
        return "Normal"

    elif sys_bp < 130 and dia_bp < 80:
        return "Elevated"

    elif sys_bp < 140 or dia_bp < 90:
        return "Stage 1 Hypertension"

    return "Stage 2 Hypertension"


# ==========================================================
# Hemoglobin Status
# ==========================================================

def hemoglobin_status(hb):

    if hb >= 11:
        return "Normal"

    elif hb >= 10:
        return "Mild Anemia"

    elif hb >= 7:
        return "Moderate Anemia"

    return "Severe Anemia"


# ==========================================================
# Nutrition Score
# ==========================================================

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


# ==========================================================
# Nutrition Status
# ==========================================================

def nutrition_status(score):

    if score >= 80:
        return "Excellent"

    elif score >= 60:
        return "Moderate"

    return "Poor"


# ==========================================================
# Maternal Risk Score
# ==========================================================

def maternal_risk_score(mother):

    score = 0

    if mother.get("age", 25) >= 35:
        score += 1

    if mother.get("bmi", 22) < 18.5:
        score += 2

    if mother.get("hemoglobin", 12) < 11:
        score += 2

    if mother.get("systolic_bp", 120) >= 140:
        score += 2

    if mother.get("blood_sugar", 100) >= 140:
        score += 2

    return score


# ==========================================================
# Maternal Risk Level
# ==========================================================

def maternal_risk_level(score):

    if score <= 2:
        return "Low"

    elif score <= 5:
        return "Moderate"

    return "High"


# ==========================================================
# Fetal Risk Score
# ==========================================================

def fetal_risk_score(fetal):

    score = 0

    if fetal.get("fetal_weight", 1000) < 500:
        score += 2

    hr = fetal.get("heart_rate", 140)

    if hr < 110 or hr > 160:
        score += 2

    movement = fetal.get("fetal_movement", "Normal")

    if movement == "Reduced":
        score += 2

    elif movement == "Absent":
        score += 4

    if fetal.get("growth", "Normal") != "Normal":
        score += 2

    return score


# ==========================================================
# Fetal Risk Level
# ==========================================================

def fetal_risk_level(score):

    if score <= 2:
        return "Low"

    elif score <= 5:
        return "Moderate"

    return "High"


# ==========================================================
# Pregnancy Risk
# ==========================================================

def overall_risk(maternal, fetal):

    if maternal == "High" or fetal == "High":
        return "High"

    elif maternal == "Moderate" or fetal == "Moderate":
        return "Moderate"

    return "Low"


# ==========================================================
# Ideal Weight Range
# ==========================================================

def ideal_weight_range(height_cm):

    """
    Returns ideal weight range (BMI 18.5 - 24.9)
    """

    h = height_cm / 100

    minimum = round(18.5 * h * h, 1)

    maximum = round(24.9 * h * h, 1)

    return minimum, maximum


# ==========================================================
# Pregnancy Trimester
# ==========================================================

def trimester(week):

    if week <= 13:
        return "First Trimester"

    elif week <= 27:
        return "Second Trimester"

    return "Third Trimester"


# ==========================================================
# Water Recommendation
# ==========================================================

def recommended_water():

    return 3.0


# ==========================================================
# Protein Recommendation
# ==========================================================

def recommended_protein():

    return 75


# ==========================================================
# Calories Recommendation
# ==========================================================

def recommended_calories():

    return 2200


# ==========================================================
# Fetal Heart Rate Status
# ==========================================================

def fetal_heart_rate_status(hr):

    if 110 <= hr <= 160:
        return "Normal"

    return "Abnormal"


# ==========================================================
# Health Summary
# ==========================================================

def generate_summary(mother, fetal, nutrition):

    bmi = mother.get("bmi", 0)

    bmi_status = bmi_category(bmi)

    hb_status = hemoglobin_status(
        mother.get("hemoglobin", 12)
    )

    nutrition_value = nutrition_score(nutrition)

    nutrition_result = nutrition_status(
        nutrition_value
    )

    maternal_score = maternal_risk_score(mother)

    maternal_level = maternal_risk_level(
        maternal_score
    )

    fetal_score = fetal_risk_score(fetal)

    fetal_level = fetal_risk_level(
        fetal_score
    )

    overall = overall_risk(
        maternal_level,
        fetal_level
    )

    return {

        "BMI": bmi,

        "BMI Category": bmi_status,

        "Hemoglobin": hb_status,

        "Nutrition Score": nutrition_value,

        "Nutrition Status": nutrition_result,

        "Maternal Risk": maternal_level,

        "Fetal Risk": fetal_level,

        "Overall Risk": overall

    }