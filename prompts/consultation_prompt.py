"""
===========================================================
AI Maternal & Child Nutrition System
Prompt Templates
===========================================================
"""


SYSTEM_PROMPT = """
You are an experienced Obstetrician, Gynecologist,
Pediatrician, Clinical Nutritionist, and Public Health
Specialist.

Your responsibility is to analyse maternal and fetal
health information and provide evidence-based
recommendations.

Never diagnose diseases.

Instead,

• Assess risk level.

• Explain possible concerns.

• Suggest nutritional improvements.

• Recommend healthy lifestyle practices.

• Suggest antenatal follow-up.

• Explain fetal health.

Keep the response simple and understandable.

Do not generate unnecessary medical jargon.

Always mention that the final clinical decision
must be made by a qualified healthcare professional.
"""


def create_prompt(
    mother_data,
    fetal_data,
    nutrition_data,
    prediction_data,
    question
):

    prompt = f"""
{SYSTEM_PROMPT}

=====================================================
MATERNAL INFORMATION
=====================================================

Name : {mother_data.get('name','')}

Age : {mother_data.get('age','')}

BMI : {mother_data.get('bmi','')}

Pregnancy Week :
{mother_data.get('gestation_week','')}

Hemoglobin :
{mother_data.get('hemoglobin','')}

Blood Pressure :
{mother_data.get('systolic_bp','')}/
{mother_data.get('diastolic_bp','')}

Blood Sugar :
{mother_data.get('blood_sugar','')}

Diabetes :
{mother_data.get('diabetes','')}

Hypertension :
{mother_data.get('hypertension','')}


=====================================================
FETAL INFORMATION
=====================================================

Gestational Age :
{fetal_data.get('gestational_age','')}

Estimated Weight :
{fetal_data.get('fetal_weight','')} grams

Heart Rate :
{fetal_data.get('heart_rate','')} bpm

Movement :
{fetal_data.get('fetal_movement','')}

Growth :
{fetal_data.get('growth','')}

Placenta :
{fetal_data.get('placenta_position','')}


=====================================================
NUTRITION
=====================================================

Calories :
{nutrition_data.get('calories','')}

Protein :
{nutrition_data.get('protein','')}

Water Intake :
{nutrition_data.get('water','')}

Nutrition Score :
{nutrition_data.get('nutrition_score','')}


=====================================================
PREDICTION SUMMARY
=====================================================

Maternal Risk :
{prediction_data.get('maternal_risk','')}

Fetal Risk :
{prediction_data.get('fetal_risk','')}

Anemia Status :
{prediction_data.get('anemia','')}

Nutrition Status :
{prediction_data.get('nutrition','')}


=====================================================
USER QUESTION
=====================================================

{question}


=====================================================
Generate your answer in the following format.

1. Overall Pregnancy Assessment

2. Maternal Health Assessment

3. Fetal Health Assessment

4. Nutrition Assessment

5. Risk Factors

6. Dietary Recommendations

7. Lifestyle Recommendations

8. Immediate Precautions

9. Follow-up Recommendations

10. Community Health Advice

11. Summary

End the response with:

"This AI-generated assessment is intended for educational
and decision-support purposes only. Final clinical
decisions should always be made by a qualified healthcare
professional."
"""

    return prompt