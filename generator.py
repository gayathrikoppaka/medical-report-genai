import os

from dotenv import load_dotenv
from google import genai

from prompts import build_medical_report_prompt


load_dotenv()


def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY was not found. "
            "Please add it to your .env file."
        )

    return genai.Client(api_key=api_key)


def generate_medical_report(
    age,
    gender,
    symptoms,
    diagnosis,
    medical_history,
    report_type
):
    prompt = build_medical_report_prompt(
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
