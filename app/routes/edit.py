from fastapi import APIRouter, HTTPException
from app.schemas.prompt_schema import (
    EditSelectedTextRequest,
    EditSelectedTextResponse
)
from app.core.gemini_client import generate_content

router = APIRouter()

@router.post(
    "/edit-selected-text",
    response_model=EditSelectedTextResponse
)
async def edit_selected_text(payload: EditSelectedTextRequest):

    if not payload.selected_text.strip():
        raise HTTPException(status_code=400, detail="No text selected")

    prompt = f"""
You are an AI document editor.

STRICT RULES:
- Modify ONLY the selected text
- Do NOT rewrite the full document
- Do NOT add explanations
- Return ONLY the modified text

Instruction:
{payload.instruction}

Selected text:
{payload.selected_text}

Context (reference only):
{payload.full_document or "N/A"}
"""

    updated_text = generate_content(prompt)

    return {
        "updated_text": updated_text.strip()
    }
