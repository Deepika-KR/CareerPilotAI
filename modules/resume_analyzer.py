
import streamlit as st

from services.resume_parser import extract_resume_text
from services.gemini_service import analyze_resume
import json


def show_resume_analyzer():

    st.title("📄 AI Resume Analyzer")

    st.write(
        "Upload your resume to receive AI-powered "
        "feedback, skill insights and improvement suggestions."
    )

    uploaded_file = st.file_uploader(
        "Upload your Resume",
        type=["pdf", "docx"]
    )

    if uploaded_file:

        st.success(f"Uploaded: {uploaded_file.name}")

        if st.button("🚀 Analyze My Resume"):

            try:
                with st.spinner("Analyzing your resume..."):

                    resume_text = extract_resume_text(uploaded_file)

                    # Save extracted resume for other modules
                    st.session_state["resume_text"] = resume_text
                    st.session_state["resume_filename"] = uploaded_file.name

                    result = analyze_resume(resume_text)

                    # Parse JSON returned by Gemini
                    if isinstance(result, str):
                        result = result.strip()

                        if result.startswith("```"):
                            result = result.split("\n", 1)[1]
                            result = result.rsplit("```", 1)[0].strip()

                        result = json.loads(result)

                # Validate response
                required_fields = [
                    "candidate_role",
                    "experience_summary",
                    "resume_score",
                    "skills",
                    "strengths",
                    "missing_skills",
                    "improvements"
                ]

                for field in required_fields:
                    if field not in result:
                        raise ValueError(
                            f"Missing AI response field: {field}"
                        )

                score = result["resume_score"]

                if (
                    isinstance(score, bool)
                    or not isinstance(score, (int, float))
                    or not 0 <= score <= 100
                ):
                    raise ValueError("Invalid resume score.")

                # Save resume score for Analytics Dashboard
                st.session_state["resume_score"] = score

                st.success("AI Resume Analysis Completed!")

                st.divider()

                # Resume score
                st.subheader("📊 Resume Quality Score")

                st.metric(
                    "Resume Score",
                    f"{score}/100"
                )

                st.progress(int(score) / 100)

                # Candidate profile
                st.subheader("👤 Candidate Profile")

                st.write("**Target Role:**", result["candidate_role"])

                st.write(
                    "**Experience Summary:**",
                    result["experience_summary"]
                )

                # Skills
                st.subheader("🛠️ Extracted Skills")

                st.write(", ".join(result["skills"]))

                # Strengths
                st.subheader("💪 Resume Strengths")

                for item in result["strengths"]:
                    st.write("✅", item)

                # Missing skills
                st.subheader("⚠️ Skill Gaps")

                for item in result["missing_skills"]:
                    st.write("•", item)

                # Improvements
                st.subheader("💡 Improvement Suggestions")

                for item in result["improvements"]:
                    st.write("•", item)

                with st.expander("View complete AI response"):
                    st.json(result)

            except Exception as error:
                st.error(f"Resume analysis failed: {error}")
