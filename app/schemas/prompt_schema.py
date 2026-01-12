from pydantic import BaseModel
from typing import Optional

class PromptRequest(BaseModel):
    document_name: str
    agreement: str
    subcategory: str
    terms: str | None = None

class PromptResponse(BaseModel):
    generated_terms: str

class EditSelectedTextRequest(BaseModel):
    selected_text: str
    instruction: str
    full_document: Optional[str] = None


class EditSelectedTextResponse(BaseModel):
    updated_text: str
