
import streamlit as st

# Import modules
from database.db import create_table
from modules.job_tracker import show_job_tracker
from modules.resume_analyzer import show_resume_analyzer
from modules.job_matcher import show_job_matcher
from modules.interview_assistant import show_interview_assistant
from modules.analytics import show_analytics



# Configure application
st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🚀",
    layout="wide"
)

# Initialize database
create_table()

# Application header
st.title("🚀 CareerPilot AI")

st.subheader(
    "Your Intelligent Job Search & Career Copilot"
)

# Sidebar navigation
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Choose Module",
    [
        "Dashboard",
        "Job Tracker",
        "Resume Analyzer",
        "Job Matcher",
        "Interview Assistant",
        "Analytics"
    ]
)

# Module navigation
if menu == "Dashboard":

    st.header("Welcome to CareerPilot AI")
    st.write("Your career management dashboard.")

elif menu == "Job Tracker":
    show_job_tracker()

elif menu == "Resume Analyzer":
    show_resume_analyzer()

elif menu == "Job Matcher":
    show_job_matcher()

elif menu == "Interview Assistant":
    show_interview_assistant()

elif menu == "Analytics":
    show_analytics()
    st.info("Coming soon!")
