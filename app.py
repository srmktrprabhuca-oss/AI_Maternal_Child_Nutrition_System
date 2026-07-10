import streamlit as st

# ==========================================================
# Import UI Pages
# ==========================================================

from ui.home import show_home
from ui.maternal_information import show_maternal_information
from ui.fetal_information import show_fetal_information
from ui.nutrition_assessment import show_nutrition_assessment
from ui.prediction_dashboard import show_prediction_dashboard
from ui.ai_consultation import show_ai_consultation
from ui.report_page import show_report_page

# ==========================================================
# Streamlit Configuration
# ==========================================================

st.set_page_config(
    page_title="AI Maternal & Child Nutrition System",
    page_icon="🤱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# Session State Initialization
# ==========================================================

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

# ==========================================================
# Custom CSS
# ==========================================================

st.markdown("""
<style>

.main-title{
    font-size:36px;
    font-weight:bold;
    color:#0B5ED7;
}

.small-text{
    color:gray;
}

hr{
    margin-top:10px;
    margin-bottom:20px;
}

</style>
""", unsafe_allow_html=True)

# ==========================================================
# Sidebar
# ==========================================================

st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/2966/2966480.png",
    width=100
)

st.sidebar.title("Maternal AI")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "👩 Mother Information",
        "👶 Fetal Information",
        "🥗 Nutrition Assessment",
        "📊 Prediction Dashboard",
        "🤖 AI Consultation",
        "📄 Report"
    ]
)

st.sidebar.markdown("---")

# st.sidebar.info(
# """
### Technology

# ✔ Python

# ✔ Streamlit

# ✔ Machine Learning

# ✔ Groq LLM

# ✔ LangChain Ready

# ✔ LangGraph Ready
# """
# )

# ==========================================================
# Header
# ==========================================================

st.markdown(
    "<div class='main-title'>AI-Enabled Maternal & Child Nutrition Risk Assessment System</div>",
    unsafe_allow_html=True
)

st.markdown(
"""
Growth Monitoring and Community Intervention System
"""
)

st.markdown("---")

# ==========================================================
# Navigation
# ==========================================================

if page == "🏠 Home":
    show_home()

elif page == "👩 Mother Information":
    show_maternal_information()

elif page == "👶 Fetal Information":
    show_fetal_information()

elif page == "🥗 Nutrition Assessment":
    show_nutrition_assessment()

elif page == "📊 Prediction Dashboard":
    show_prediction_dashboard()

elif page == "🤖 AI Consultation":
    show_ai_consultation()

elif page == "📄 Report":
    show_report_page()

# ==========================================================
# Footer
# ==========================================================

st.markdown("---")

st.caption(
"""
AI-Enabled Maternal & Child Nutrition Risk Assessment System

Version 1.0

Developed By
Dr. A.Prabhu Chakkaravarthy  M.E, M.B.A, Ph.D., PDF (NKUST-Taiwan).
Associate Professor,
Department of Networking and Communications, 
School of Computing, College of Engineering and Technology,
SRM Institute of Science & Technology, Kattankulathur - 603203
Chengalpattu Dt.,Tamilnadu, India.
Mobile No:+91-9003256754.
Mail ID: prabhuca@srmist.edu.in
"""
)