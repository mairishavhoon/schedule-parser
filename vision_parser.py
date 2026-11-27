from google import genai
from google.genai import types
from PIL import Image
from models import ScheduleExtraction

def parse_schedule_image(image_path: str, employee_name: str = "Sharma, Rishav") -> ScheduleExtraction:
    client = genai.Client()
    img = Image.open(image_path)

    prompt = f"""
    You are a precision document extraction engine analyzing a photograph of German supermarket shift schedules (Einsatzpläne).
    There may be multiple stacked printed sheets in the image (e.g. KW 47, KW 48).
    Your target employee is "{employee_name}", located in the 'Lager' (warehouse) section.

    Extraction instructions:
    1. For EACH visible weekly sheet, add an entry to the 'weeks' list.
    2. Extract the dates from the column headers and calendar week (KW).
    3. Find the row for "{employee_name}".
    4. Extract the printed start_time and end_time.
    5. If 'Pause (0:30)' is present, record pause_minutes=30.
    6. If a day is blank or marked with 'U' (Urlaub), mark is_off=True and leave times as null.
    7. Set employee_name to "{employee_name}".
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=[img, prompt],
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ScheduleExtraction,
            temperature=0.0,
        ),
    )

    return ScheduleExtraction.model_validate_json(response.text)