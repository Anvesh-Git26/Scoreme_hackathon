from pydantic import BaseModel, Field
from typing import List, Dict, Any

class ConfigureRequest(BaseModel):
    policy_text: str = Field(..., description="The plain text string representing a business owner's policy")

class WorkflowConfig(BaseModel):
    workflow_name: str
    fields_to_extract: List[str]
    stages: Dict[str, Any]  # json-logic-py compatible rules
