"""
===========================================================
AI-Enabled Maternal & Child Nutrition System
Helper Functions
===========================================================
"""

import streamlit as st
import json
from datetime import datetime


# ===========================================================
# Session State Initialization
# ===========================================================

def initialize_session():

    default_state = {

        "mother_data": {},

        "fetal_data": {},

        "nutrition_data": {},

        "prediction": {},

        "ai_response": ""

    }

    for key, value in default_state.items():

        if key not in st.session_state:

            st.session_state[key] = value


# ===========================================================
# Reset Entire Application
# ===========================================================

def clear_session():

    keys = [

        "mother_data",

        "fetal_data",

        "nutrition_data",

        "prediction",

        "ai_response"

    ]

    for key in keys:

        if key in st.session_state:

            del st.session_state[key]


# ===========================================================
# Check Required Data
# ===========================================================

def data_available():

    return (

        "mother_data" in st.session_state and

        "fetal_data" in st.session_state and

        "nutrition_data" in st.session_state

    )


# ===========================================================
# Validate Mother Information
# ===========================================================

def validate_mother(data):

    required = [

        "name",

        "age",

        "height",

        "weight",

        "hemoglobin"

    ]

    missing = []

    for field in required:

        if field not in data or data[field] == "":

            missing.append(field)

    return missing


# ===========================================================
# Validate Fetal Information
# ===========================================================

def validate_fetal(data):

    required = [

        "gestational_age",

        "fetal_weight",

        "heart_rate"

    ]

    missing = []

    for field in required:

        if field not in data:

            missing.append(field)

    return missing


# ===========================================================
# Validate Nutrition Information
# ===========================================================

def validate_nutrition(data):

    required = [

        "calories",

        "protein",

        "nutrition_score"

    ]

    missing = []

    for field in required:

        if field not in data:

            missing.append(field)

    return missing


# ===========================================================
# Save JSON
# ===========================================================

def save_json(filename, data):

    with open(filename, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)


# ===========================================================
# Load JSON
# ===========================================================

def load_json(filename):

    with open(filename, "r", encoding="utf-8") as file:

        return json.load(file)


# ===========================================================
# Current Date
# ===========================================================

def current_date():

    return datetime.now().strftime("%d-%m-%Y")


# ===========================================================
# Current Time
# ===========================================================

def current_time():

    return datetime.now().strftime("%H:%M:%S")


# ===========================================================
# Report Header
# ===========================================================

def report_header():

    return f"""

========================================================

AI-Enabled Maternal & Child Nutrition System

Generated Date : {current_date()}

Generated Time : {current_time()}

========================================================

"""


# ===========================================================
# Download Report Text
# ===========================================================

def create_text_report():

    mother = st.session_state.get("mother_data", {})

    fetal = st.session_state.get("fetal_data", {})

    nutrition = st.session_state.get("nutrition_data", {})

    prediction = st.session_state.get("prediction", {})

    ai = st.session_state.get("ai_response", "")

    report = report_header()

    report += "\nMOTHER INFORMATION\n"

    report += json.dumps(mother, indent=4)

    report += "\n\nFETAL INFORMATION\n"

    report += json.dumps(fetal, indent=4)

    report += "\n\nNUTRITION INFORMATION\n"

    report += json.dumps(nutrition, indent=4)

    report += "\n\nPREDICTION\n"

    report += json.dumps(prediction, indent=4)

    report += "\n\nAI CONSULTATION\n"

    report += ai

    return report


# ===========================================================
# Success Message
# ===========================================================

def success(message):

    st.success(message)


# ===========================================================
# Error Message
# ===========================================================

def error(message):

    st.error(message)


# ===========================================================
# Warning Message
# ===========================================================

def warning(message):

    st.warning(message)


# ===========================================================
# Information Message
# ===========================================================

def info(message):

    st.info(message)


# ===========================================================
# Display Section Title
# ===========================================================

def section(title):

    st.markdown(f"## {title}")


# ===========================================================
# Divider
# ===========================================================

def divider():

    st.divider()


# ===========================================================
# Patient Summary
# ===========================================================

def patient_summary():

    mother = st.session_state.get("mother_data", {})

    fetal = st.session_state.get("fetal_data", {})

    prediction = st.session_state.get("prediction", {})

    nutrition = st.session_state.get("nutrition_data", {})

    return {

        "Mother Name": mother.get("name"),

        "Age": mother.get("age"),

        "BMI": mother.get("bmi"),

        "Pregnancy Week": mother.get("gestation_week"),

        "Hemoglobin": mother.get("hemoglobin"),

        "Maternal Risk": prediction.get("maternal_risk"),

        "Fetal Risk": prediction.get("fetal_risk"),

        "Nutrition Score": nutrition.get("nutrition_score"),

        "Fetal Weight": fetal.get("fetal_weight")

    }


# ===========================================================
# Print Summary
# ===========================================================

def display_summary():

    summary = patient_summary()

    st.table(summary)


# ===========================================================
# Application Footer
# ===========================================================

def footer():

    st.markdown("---")

    st.caption(

        "AI-Enabled Maternal & Child Nutrition Risk Assessment System | Demo Version 1.0"

    )