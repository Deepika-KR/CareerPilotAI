
import streamlit as st
import pandas as pd
import plotly.express as px

from database.db import get_all_jobs


def show_analytics():

    st.title("📊 CareerPilot AI Analytics")

    st.write(
        "Track your job search progress and AI career readiness."
    )

    # -----------------------------------
    # JOB APPLICATION DATA
    # -----------------------------------

    jobs = get_all_jobs()

    columns = [
        "id",
        "company",
        "job_title",
        "location",
        "job_url",
        "applied_date",
        "status",
        "notes"
    ]

    df = pd.DataFrame(jobs, columns=columns)

    total_jobs = len(df)

    if total_jobs > 0:

        status_counts = (
            df["status"]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
            .str.lower()
            .value_counts()
        )

        applied = status_counts.get("applied", 0)
        interviews = status_counts.get("interview", 0)
        offers = status_counts.get("offer", 0)
        rejected = status_counts.get("rejected", 0)

    else:

        applied = 0
        interviews = 0
        offers = 0
        rejected = 0

    # -----------------------------------
    # JOB APPLICATION KPI CARDS
    # -----------------------------------

    st.header("💼 Job Application Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Applications", total_jobs)
    col2.metric("Applied", applied)
    col3.metric("Interviews", interviews)
    col4.metric("Offers", offers)

    col1, col2 = st.columns(2)

    col1.metric("Rejected", rejected)

    if total_jobs > 0:

        interview_rate = (
            interviews / total_jobs
        ) * 100

    else:

        interview_rate = 0

    col2.metric(
        "Interview Rate",
        f"{interview_rate:.1f}%"
    )

    st.divider()

    # -----------------------------------
    # APPLICATION STATUS CHART
    # -----------------------------------

    st.header("📈 Application Status Distribution")

    if total_jobs > 0:

        chart_df = (
            df["status"]
            .fillna("Unknown")
            .value_counts()
            .reset_index()
        )

        chart_df.columns = ["Status", "Count"]

        fig = px.pie(
            chart_df,
            names="Status",
            values="Count",
            hole=0.45,
            title="Job Application Status"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Recent Applications")

        st.dataframe(
            df[
                [
                    "company",
                    "job_title",
                    "status",
                    "applied_date"
                ]
            ].head(10),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No job applications found. "
            "Add applications in the Job Tracker."
        )

    st.divider()

    # -----------------------------------
    # AI CAREER READINESS
    # -----------------------------------

    st.header("🤖 AI Career Readiness")

    resume_score = st.session_state.get("resume_score")
    job_match_score = st.session_state.get(
        "job_match_score"
    )

    evaluations = st.session_state.get(
        "mock_evaluations", {}
    )

    interview_scores = [
        item["score"]
        for item in evaluations.values()
        if isinstance(item, dict)
        and isinstance(item.get("score"), (int, float))
        and not isinstance(item.get("score"), bool)
    ]

    interview_average = (
        sum(interview_scores) / len(interview_scores)
        if interview_scores else None
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Resume Score",
            f"{resume_score}/100"
            if resume_score is not None else "Not available"
        )

        if resume_score is not None:
            st.progress(resume_score / 100)

    with col2:

        st.metric(
            "Job Match Score",
            f"{job_match_score}/100"
            if job_match_score is not None else "Not available"
        )

        if job_match_score is not None:
            st.progress(job_match_score / 100)

    with col3:

        st.metric(
            "Mock Interview Average",
            f"{interview_average:.1f}/100"
            if interview_average is not None else "Not available"
        )

        if interview_average is not None:
            st.progress(interview_average / 100)

    st.divider()

    # -----------------------------------
    # CAREER READINESS SUMMARY
    # -----------------------------------

    st.header("🎯 Career Readiness Summary")

    available_scores = [
        score
        for score in [
            resume_score,
            job_match_score,
            interview_average
        ]
        if isinstance(score, (int, float))
        and not isinstance(score, bool)
        and 0 <= score <= 100
    ]

    if available_scores:

        overall_score = (
            sum(available_scores) / len(available_scores)
        )

        st.metric(
            "Overall AI Readiness Score",
            f"{overall_score:.1f}/100"
        )

        st.progress(overall_score / 100)

        st.caption(
            "Average of the available AI scores. "
            "This is an indicative learning metric, "
            "not a prediction of hiring success."
        )

    else:

        st.info(
            "Complete Resume Analysis, Job Matching "
            "and Mock Interview to generate your "
            "career readiness summary."
        )
