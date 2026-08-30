
import json
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY_PATH = os.getenv("XYZ")

SCHEMA = {
    "name": "shoe_rubric",
    "schema": {
        "type": "object",
        "properties": {
            "weight": {"type": ["string", "null"]},
            "available_sizes": {"type": ["string", "null"]},
            "materials": {"type": ["string", "null"]},
            "durability": {"type": ["string", "null"]},
            "recommended_activity": {"type": ["string", "null"]},
            "upper": {"type": ["string", "null"]},
            "midsole": {"type": ["string", "null"]},
            "outsole": {"type": ["string", "null"]},
            "flat_cut": {"type": ["string", "null"]},
            "design": {"type": ["string", "null"]},
            "toe_style": {"type": ["string", "null"]},
            "fastening": {"type": ["string", "null"]},
            "fit_width": {"type": ["string", "null"]},
            "recommended_conditions": {"type": ["string", "null"]},
        },
        "required": [
            "weight", "available_sizes", "materials", "durability",
            "recommended_activity", "upper", "midsole", "outsole",
            "flat_cut", "design", "toe_style", "fastening",
            "fit_width", "recommended_conditions",
        ],
        "additionalProperties": False,
    },
    "strict": True,
}

SYSTEM_PROMPT = """Extract the requested shoe fields from the input text.
Use null for anything not explicitly present in the text — never guess."""


def extract(unstructured_text: str) -> dict:
    response = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": unstructured_text},
            ],
            "response_format": {"type": "json_schema", "json_schema": SCHEMA},
            "temperature": 0,
        },
    )
    response.raise_for_status()  # raises an error if the request failed
    content = response.json()["choices"][0]["message"]["content"]
    return json.loads(content)


if __name__ == "__main__":
    # quick manual test when running this file directly
    result = extract("your messy scraped text goes here")
    print(json.dumps(result, indent=2))
