import os
import streamlit as st

from dotenv import load_dotenv
from google import genai

from prompts import build_medical_report_prompt


load_dotenv()


def get_api_key():

    # First try Streamlit Cloud secrets
    try:
        if "GEMINI_API_KEY" in st.secrets:
            return st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass

    # Then try local .env
    return os.getenv("GEMINI_API_KEY")


def get_client():

    api_key = get_api_key()

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is not configured."
        )

    return genai.Client(api_key=api_key)


def generate_medical_report(
    patient_name,
    age,
    gender,
    symptoms,
    diagnosis,
    medical_history,
    report_type
):

    prompt = build_medical_report_prompt(
        patient_name=patient_name,
        age=age,
        gender=gender,
        symptoms=symptoms,
        diagnosis=diagnosis,
        medical_history=medical_history,
        report_type=report_type
    )

    client = get_client()

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.text
