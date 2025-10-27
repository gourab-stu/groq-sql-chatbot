from pydantic import BaseModel
from typing import Any, Dict, List


class ValidationStatus(BaseModel):
    is_valid: bool
    syntax_errors: list[str]


class LLMResponse(BaseModel):
    query: str
    query_type: str
    tables_used: list[str]
    estimated_complexity: str
    execution_notes: list[str]
    validation_status: ValidationStatus
    db_response: List[Dict[str, Any]] | None
    db_message: str | None


class Queries(BaseModel):
    responses: list[LLMResponse]
