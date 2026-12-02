
import streamlit as st
import pandas as pd

from database.db import (
    add_job,
    get_all_jobs,
    delete_job,
    update_status
)


def show_job_tracker():

    st.title("💼 Job Application Tracker")

    st.subheader("Add New Application")

    with st.form("job_form"):

        company = st.text_input("Company Name")
        title = st.text_input("Job Title")
        location = st.text_input("Location")
        url = st.text_input("Job URL")

        applied_date = st.date_input("Applied Date")

        status = st.selectbox(
            "Application Status",
            ["Applied", "Screening", "Interview",
             "Offer", "Rejected"]
        )

        notes = st.text_area("Notes")

        submitted = st.form_submit_button(
            "Add Application"
        )

        if submitted:

            if not company.strip() or not title.strip():
                st.error("Company and Job Title are required.")

            else:
                add_job(
                    company, title, location,
                    url, str(applied_date),
                    status, notes
                )

                st.success("Job application saved!")
                st.rerun()

    st.divider()

    st.subheader("My Applications")

    jobs = get_all_jobs()

    if jobs:

        columns = [
            "ID", "Company", "Job Title",
            "Location", "Job URL",
            "Applied Date", "Status", "Notes"
        ]

        df = pd.DataFrame(jobs, columns=columns)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        selected_id = st.selectbox(
            "Select Job ID",
            df["ID"].tolist()
        )

        new_status = st.selectbox(
            "Update Status",
            ["Applied", "Screening", "Interview",
             "Offer", "Rejected"]
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Update Status"):
                update_status(selected_id, new_status)
                st.success("Status updated!")
                st.rerun()

        with col2:
            if st.button("Delete Application"):
                delete_job(selected_id)
                st.success("Application deleted!")
                st.rerun()

    else:
        st.info("No applications added yet.")
