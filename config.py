"""
==========================================================
AI-Enabled Maternal & Child Nutrition Risk Assessment System
Configuration File
==========================================================
"""

import os
from dotenv import load_dotenv

# ----------------------------------------------------------
# Load Environment Variables
# ----------------------------------------------------------

load_dotenv()

# ----------------------------------------------------------
# Application Information
# ----------------------------------------------------------

APP_NAME = "AI-Enabled Maternal & Child Nutrition System"

APP_VERSION = "1.0"

APP_DESCRIPTION = (
    "Growth Monitoring and Community Intervention System "
    "for Improving Rural Health Outcomes"
)

# ----------------------------------------------------------
# Streamlit Settings
# ----------------------------------------------------------

PAGE_TITLE = APP_NAME

PAGE_ICON = "🤱"

LAYOUT = "wide"

SIDEBAR_STATE = "expanded"

# ----------------------------------------------------------
# Groq Configuration
# ----------------------------------------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# Recommended Groq Model
# You can change this later if needed.

GROQ_MODEL = "llama-3.3-70b-versatile"

# ----------------------------------------------------------
# Prediction Labels
# ----------------------------------------------------------

RISK_LEVELS = [
    "Low",
    "Moderate",
    "High"
]

# ----------------------------------------------------------
# BMI Categories
# ----------------------------------------------------------

BMI_CATEGORIES = {

    "Underweight": (0, 18.5),

    "Normal": (18.5, 24.9),

    "Overweight": (25.0, 29.9),

    "Obese": (30.0, 100)

}

# ----------------------------------------------------------
# Hemoglobin Levels (Pregnancy)
# ----------------------------------------------------------

HB_LEVEL = {

    "Normal": 11.0,

    "Mild": 10.0,

    "Moderate": 7.0,

    "Severe": 0.0

}

# ----------------------------------------------------------
# Default Nutrition Values
# ----------------------------------------------------------

DEFAULT_CALORIES = 2200

DEFAULT_PROTEIN = 75

DEFAULT_WATER = 3.0

# ----------------------------------------------------------
# Report Information
# ----------------------------------------------------------

REPORT_TITLE = "Maternal and Child Health Report"

REPORT_AUTHOR = "AI Maternal Health System"

# ----------------------------------------------------------
# Footer
# ----------------------------------------------------------

FOOTER = (
    "AI-Enabled Maternal & Child Nutrition Risk Assessment "
    "System | Version 1.0"
)