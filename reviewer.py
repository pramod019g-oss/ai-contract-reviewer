import json
import re
from PyPDF2 import PdfReader
from openai import OpenAI

client = OpenAI()


def extract_text(uploaded_file):
    """Extract text from PDF or TXT."""
    if uploaded_file.name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    else:
        return uploaded_file.read().decode("utf-8")


def review_contract(uploaded_file, focus: str) -> dict:
    """Send contract to GPT-4 for structured review."""
    contract_text = extract_text(uploaded_file)

    # Truncate if too long
    if len(contract_text) > 12000:
        contract_text = contract_text[:12000] + "\n\n[Contract truncated for analysis...]"

    prompt = f"""You are an expert contract lawyer and risk analyst. Review the following contract with focus on: {focus}

CONTRACT:
{contract_text}

Respond ONLY with a valid JSON object in this exact format:
{{
  "risk_level": "Low | Medium | High",
  "clause_count": <number>,
  "red_flags": <number>,
  "summary": "<2-3 sentence summary of the contract>",
  "findings": [
    {{
      "title": "<finding title>",
      "severity": "Low | Medium | High",
      "detail": "<detailed explanation of this finding>"
    }}
  ],
  "recommendations": "<bullet point recommendations as markdown>",
  "full_analysis": "<comprehensive paragraph analysis>"
}}

Identify at least 3-5 key findings. Be specific and actionable."""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
        max_tokens=2000
    )

    raw = response.choices[0].message.content.strip()

    # Strip markdown code fences if present
    raw = re.sub(r"```json|```", "", raw).strip()

    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        result = {
            "risk_level": "Unknown",
            "clause_count": 0,
            "red_flags": 0,
            "summary": raw,
            "findings": [],
            "recommendations": "Could not parse structured response. See summary above.",
            "full_analysis": raw
        }

    return result
