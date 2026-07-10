import streamlit as st

# Try importing Groq client
try:
    from llm.groq_client import ask_groq
    GROQ_AVAILABLE = True
except Exception:
    GROQ_AVAILABLE = False


def build_patient_summary():

    mother = st.session_state.get("mother_data", {})
    fetal = st.session_state.get("fetal_data", {})
    nutrition = st.session_state.get("nutrition_data", {})
    prediction = st.session_state.get("prediction", {})

    summary = f"""
Mother Details
--------------
Name : {mother.get('name','')}
Age : {mother.get('age','')}
BMI : {mother.get('bmi','')}
Gestation Week : {mother.get('gestation_week','')}
Hemoglobin : {mother.get('hemoglobin','')}
Blood Pressure : {mother.get('systolic_bp','')}/{mother.get('diastolic_bp','')}
Blood Sugar : {mother.get('blood_sugar','')}

Prediction
----------
Maternal Risk : {prediction.get('maternal_risk','')}
Anemia : {prediction.get('anemia','')}
Nutrition : {prediction.get('nutrition','')}

Fetal Details
-------------
Fetal Weight : {fetal.get('fetal_weight','')}
Heart Rate : {fetal.get('heart_rate','')}
Movement : {fetal.get('fetal_movement','')}
Growth : {fetal.get('growth','')}

Nutrition Score : {nutrition.get('nutrition_score','')}
"""

    return summary


def local_ai_response(question):

    mother = st.session_state.get("mother_data", {})
    prediction = st.session_state.get("prediction", {})

    response = ""

    if mother.get("hemoglobin", 12) < 11:
        response += "• Mother appears to have low hemoglobin. Increase iron-rich foods and continue iron tablets.\n\n"

    if mother.get("bmi", 22) < 18.5:
        response += "• BMI indicates underweight. Increase calorie and protein intake.\n\n"

    if mother.get("systolic_bp", 120) >= 140:
        response += "• Blood pressure is elevated. Regular monitoring is advised.\n\n"

    if prediction.get("maternal_risk") == "High":
        response += "• High-risk pregnancy. Consult an obstetrician immediately.\n\n"

    if response == "":
        response = "Mother and fetus appear healthy based on the available information. Continue routine antenatal care and maintain a balanced diet."

    response += "\n\nQuestion Asked:\n" + question

    return response


def show_ai_consultation():

    st.title("🤖 AI Consultation")

    st.write("Ask questions about the mother's and baby's health.")

    st.divider()

    if "prediction" not in st.session_state:

        st.warning("Please complete the Prediction Dashboard first.")

        return

    patient_summary = build_patient_summary()

    with st.expander("Patient Summary"):

        st.text(patient_summary)

    st.divider()

    question = st.text_area(

        "Ask AI",

        placeholder="Example: Suggest a diet plan for this mother."

    )

    if st.button("Generate AI Recommendation", use_container_width=True):

        if question.strip() == "":

            st.warning("Please enter a question.")

            return

        with st.spinner("Generating response..."):

            if GROQ_AVAILABLE:

                prompt = f"""

You are an experienced Obstetrician, Gynecologist and Clinical Nutritionist.

Patient Information

{patient_summary}

Question

{question}

Provide

1. Risk Summary

2. Nutrition Advice

3. Pregnancy Care

4. Baby Care

5. Lifestyle Advice

6. Follow-up Recommendation

"""

                answer = ask_groq(prompt)

            else:

                answer = local_ai_response(question)

        st.success("AI Response")

        st.write(answer)

        st.session_state["ai_response"] = answer

    st.divider()

    st.info(
        "Tip: Connect your Groq API in llm/groq_client.py to replace the local demo response with real AI-generated recommendations."
    )