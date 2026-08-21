import streamlit as st

from database import (
    create_table,
    save_report,
    get_all_reports,
    delete_report
)

from generator import generate_medical_report


# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------

st.set_page_config(
    page_title="Synthetic Medical Report Generator",
    page_icon="🏥",
    layout="wide"
)


# ---------------------------------------------------
# INITIALIZE DATABASE
# ---------------------------------------------------

create_table()


# ---------------------------------------------------
# APP TITLE
# ---------------------------------------------------

st.title("🏥 Synthetic Medical Report Generator")

st.caption(
    "Generative AI College Project — "
    "Uses fictional patient information only."
)

st.warning(
    "This application is for educational purposes only. "
    "Do not enter real patient information."
)


# ---------------------------------------------------
# SIDEBAR NAVIGATION
# ---------------------------------------------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Generate Report",
        "Previous Reports",
        "About Project"
    ]
)


# ===================================================
# PAGE 1 - GENERATE REPORT
# ===================================================

if page == "Generate Report":

    st.header("Generate Synthetic Medical Report")

    with st.form("medical_report_form"):

        col1, col2 = st.columns(2)

        with col1:

            patient_name = st.text_input(
                "Patient Name",
                placeholder="Enter a patient name"
            )

            age = st.number_input(
                "Patient Age",
                min_value=0,
                max_value=120,
                value=30
            )

            gender = st.selectbox(
                "Gender",
                [
                    "Male",
                    "Female",
                    "Other",
                    "Not specified"
                ]
            )

            report_type = st.selectbox(
                "Report Type",
                [
                    "General Medical Report",
                    "Clinical Summary",
                    "Discharge Summary",
                    "Lab Report Summary",
                    "Consultation Report"
                ]
            )

        with col2:

            symptoms = st.text_area(
                "Symptoms",
                placeholder=(
                    "Example: fever, cough, headache, "
                    "fatigue, chest discomfort..."
                )
            )

            diagnosis = st.text_input(
                "Diagnosis / Suspected Condition",
                placeholder=(
                    "Example: Pneumonia, Migraine, "
                    "Diabetes, or leave blank"
                )
            )

            medical_history = st.text_area(
                "Medical History",
                placeholder=(
                    "Example: Hypertension, asthma, "
                    "previous surgery, or leave blank"
                )
            )

        submitted = st.form_submit_button(
            "Generate Report",
            type="primary"
        )


    # ------------------------------------------------
    # HANDLE GENERATION
    # ------------------------------------------------

    if submitted:

        if not symptoms.strip():

            st.error(
                "Please enter at least one symptom."
            )

        else:

            try:

                with st.spinner(
                    "Generating synthetic medical report..."
                ):

                    report = generate_medical_report(
                        patient_name=patient_name,
                        age=age,
                        gender=gender,
                        symptoms=symptoms,
                        diagnosis=diagnosis,
                        medical_history=medical_history,
                        report_type=report_type
                    )

                    save_report(
                        patient_name=patient_name,
                        age=age,
                        gender=gender,
                        symptoms=symptoms,
                        diagnosis=diagnosis,
                        medical_history=medical_history,
                        report_type=report_type,
                        generated_report=report
                    )

                st.success(
                    "Report generated and saved successfully."
                )

                st.divider()

                st.subheader("Generated Report")

                st.markdown(report)

                st.download_button(
                    label="Download Report",
                    data=report,
                    file_name="synthetic_medical_report.txt",
                    mime="text/plain"
                )

            except Exception as error:

                st.error(
                    f"Something went wrong: {error}"
                )


# ===================================================
# PAGE 2 - PREVIOUS REPORTS
# ===================================================

elif page == "Previous Reports":

    st.header("Previous Reports")

    reports = get_all_reports()

    if not reports:

        st.info(
            "No reports have been generated yet."
        )

    else:

        st.write(
            f"Total reports stored: **{len(reports)}**"
        )

        for report in reports:

            (
                report_id,
                patient_name,
                age,
                gender,
                symptoms,
                diagnosis,
                medical_history,
                report_type,
                generated_report,
                created_at
            ) = report

            title = (
                f"Report #{report_id} - "
                f"{report_type} - "
                f"{created_at}"
            )

            with st.expander(title):

                col1, col2 = st.columns(2)

                with col1:

                    st.write(
                        f"**Patient Name:** "
                        f"{patient_name or 'Not provided'}"
                    )

                    st.write(
                        f"**Age:** {age}"
                    )

                    st.write(
                        f"**Gender:** {gender}"
                    )

                    st.write(
                        f"**Diagnosis:** "
                        f"{diagnosis or 'Not provided'}"
                    )

                with col2:

                    st.write(
                        f"**Symptoms:** {symptoms}"
                    )

                    st.write(
                        "**Medical History:** "
                        f"{medical_history or 'Not provided'}"
                    )

                st.divider()

                st.markdown(
                    generated_report
                )

                st.download_button(
                    label=f"Download Report #{report_id}",
                    data=generated_report,
                    file_name=(
                        f"synthetic_report_{report_id}.txt"
                    ),
                    mime="text/plain",
                    key=f"download_{report_id}"
                )

                if st.button(
                    "Delete Report",
                    key=f"delete_{report_id}"
                ):

                    delete_report(report_id)

                    st.success(
                        f"Report #{report_id} deleted."
                    )

                    st.rerun()


# ===================================================
# PAGE 3 - ABOUT
# ===================================================

elif page == "About Project":

    st.header("About This Project")

    st.write("""
    ### Project Title

    Synthetic Medical Report Generator using Generative AI

    ### Objective

    The purpose of this project is to demonstrate how
    Generative AI can convert structured fictional patient
    information into a readable synthetic medical report.

    ### Technologies Used

    - Python
    - Streamlit
    - SQLite
    - Gemini API
    - Generative AI / Large Language Models

    ### Main Features

    - Enter fictional patient information
    - Generate medical-style reports using AI
    - Support different report types
    - Store generated reports in SQLite
    - View previous reports
    - Download reports
    - Delete reports

    ### Important Note

    This application uses synthetic information only
    and is intended for educational demonstration.

    It must not be used for diagnosis, treatment,
    or real-world clinical decision-making.
    """)
