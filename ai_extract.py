import os, json
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def ai_extract(text):
    prompt = f"""Read this document and return ONLY valid JSON with these keys:
document_type, number, date, total, currency, email
Use null for anything not found.

Document:
{text}"""
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    raw = response.text.strip().strip("`").replace("json", "", 1).strip()
    return json.loads(raw)

if __name__ == "__main__":
    from extract_text import extract_text
    print(ai_extract(extract_text("sample-invoice.pdf")))