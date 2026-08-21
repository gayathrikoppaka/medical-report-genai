def clean_value(value):
    """
    Converts empty values into 'Not provided'.
    """

    if value is None:
        return "Not provided"

    if isinstance(value, str) and not value.strip():
        return "Not provided"

    return str(value).strip()


def build_medical_report_prompt(
    patient_name,
    age,
    gender,
    symptoms,
    diagnosis,
    medical_history,
    report_type
):
    """
    Creates a generic prompt that can work
    with many different patient inputs.
    """

    patient_name = clean_value(patient_name)
    age = clean_value(age)
    gender = clean_value(gender)
    symptoms = clean_value(symptoms)
    diagnosis = clean_value(diagnosis)
    medical_history = clean_value(medical_history)
    report_type = clean_value(report_type)

    prompt = f"""
You are a synthetic medical report generator used only for a college educational project.

The information below belongs to a fictional patient.

PATIENT INFORMATION

Patient name:
{patient_name}

Age:
{age}

Gender:
{gender}

Symptoms:
{symptoms}

Diagnosis or suspected condition:
{diagnosis}

Medical history:
{medical_history}

Requested report type:
{report_type}


TASK

Generate a short, clear, professional-looking synthetic medical report
using the information supplied above.

Adapt the report structure based on the requested report type.


IMPORTANT RULES

1. Use only the patient information provided.

2. Do not invent real patient names, phone numbers, addresses,
   hospital numbers, medical record numbers, or other identifying information.

3. If the diagnosis is not provided, do not make a definite diagnosis.
   Instead state that the diagnosis is not provided or that further
   clinical evaluation would normally be required.

4. If medical history is not provided, write "Not provided" when appropriate.

5. Do not invent exact laboratory values unless laboratory values
   are explicitly given by the user.

6. Do not invent medications or treatment doses unless they
   are supplied in the input.

7. Do not claim that this report was written or approved by a real doctor.

8. Keep the language simple enough for an educational demonstration.

9. Make the report appropriate for the requested report type.

10. End the report with exactly this statement:

SYNTHETIC MEDICAL REPORT — FOR EDUCATIONAL USE ONLY — NOT FOR CLINICAL USE


Suggested structure:

SYNTHETIC MEDICAL REPORT

Report Type:
...

Patient Information:
...

Presenting Symptoms:
...

Relevant Medical History:
...

Diagnosis / Clinical Impression:
...

Clinical Summary:
...

General Notes:
...

SYNTHETIC MEDICAL REPORT — FOR EDUCATIONAL USE ONLY — NOT FOR CLINICAL USE
"""

    return prompt
