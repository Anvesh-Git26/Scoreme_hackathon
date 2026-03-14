from pydantic import BaseModel, Field
from typing import Dict, Any, Optional

class ExecuteRequest(BaseModel):
    workflow_name: str
    user_data_text: str = Field(..., description="Raw user data text")

class ExecuteResponse(BaseModel):
    workflow_name: str
    status: str
    extracted_data: Dict[str, Any]
    evaluation_result: bool
    audit_log_entry: Optional[Dict[str, Any]] = None
