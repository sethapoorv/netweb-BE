from fastapi import APIRouter, HTTPException
from app.schemas.prompt_schema import PromptRequest, PromptResponse
from app.core.config import GEMINI_API_KEY, GEMINI_MODEL
import google.generativeai as genai
import logging

router = APIRouter()

genai.configure(api_key=GEMINI_API_KEY)

# ------------------ FALLBACK CONTENT ------------------

def fallback_markdown(payload: PromptRequest) -> str:
    return f"""
# {payload.document_name or "Corporate Governance Document"}

**Agreement Type:** {payload.agreement or "Governance"}  
**Subcategory:** {payload.subcategory or "Corporate"}  
**Effective Date:** October 26, 2023  

---

## Article I: Definitions

### Section 1.1 Defined Terms

| Term | Definition |
|-----|-----------|
| **Company** | The entity governed by this agreement. |
| **Board** | The Board of Directors of the Company. |
| **Shareholder** | Any holder of equity in the Company. |

---

## Article II: Governance Structure

### Section 2.1 Board Authority
The Board shall have full authority to manage and direct the business and affairs of the Company in accordance with applicable laws.

### Section 2.2 Committees
1. The Board may establish committees as required.
2. Each committee shall operate under a written charter.

---

## Article III: Meetings

### Section 3.1 Regular Meetings
1. Regular meetings shall be held at intervals determined by the Board.
2. Notice shall be provided at least seven (7) days in advance.

### Section 3.2 Quorum
A majority of the directors shall constitute a quorum.

---

## Article IV: Miscellaneous

### Section 4.1 Amendments
These bylaws may be amended by a majority vote of the Board.

### Section 4.2 Governing Law
This Agreement shall be governed by the laws of the applicable jurisdiction.
""".strip()

# ------------------ MAIN ROUTE ------------------

@router.post("/generate-terms", response_model=PromptResponse)
def generate_content(payload: PromptRequest):
    try:
        model = genai.GenerativeModel(GEMINI_MODEL)

        prompt = f"""
You are a senior corporate legal expert.

Generate a WELL-FORMATTED legal document using STRICT MARKDOWN.

Formatting rules (VERY IMPORTANT):
- Use `#` for main title
- Use `##` for Articles
- Use `###` for Sections
- Use bullet points where applicable
- Use numbered clauses (1.1, 1.2, etc.)
- Use tables ONLY when defining terms
- Do NOT use *** or decorative separators
- Keep spacing clean and readable
- Do NOT write everything in one paragraph

Document details:
- Document Name: {payload.document_name}
- Agreement Type: {payload.agreement}
- Subcategory: {payload.subcategory}
- Additional Notes: {payload.terms or "None"}

The output MUST be professional, readable, and ready for a document editor.
"""

        response = model.generate_content(prompt)

        return {
            "generated_terms": response.text
        }

    except Exception as e:
        logging.error(f"Gemini failed, using fallback. Error: {str(e)}")

        return {
            "generated_terms": fallback_markdown(payload)
        }
