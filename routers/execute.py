from fastapi import APIRouter, HTTPException, Header
from datetime import datetime, timezone
from models.execution import ExecuteRequest, ExecuteResponse
from services.llm import extract_data_mock
from services.engine import evaluate_rules
from store.memory import configs, audit_log, state_store
from typing import Optional

router = APIRouter()

@router.post("/execute", response_model=ExecuteResponse)
def execute_workflow(
    request: ExecuteRequest,
    idempotency_key: str = Header(..., alias="Idempotency-Key")
):
    """
    Executes a configured workflow based on user data.
    """
    # Action 1: Idempotency Check
    if idempotency_key in state_store:
        cached_result = state_store[idempotency_key]
        return ExecuteResponse(**cached_result)

    # Validate workflow exists
    if request.workflow_name not in configs:
        raise HTTPException(
            status_code=404, 
            detail=f"Workflow '{request.workflow_name}' not found. Please configure it first."
        )
        
    workflow_config = configs[request.workflow_name]
    
    # Action 2: Extraction (Mock LLM)
    extracted_data = extract_data_mock(workflow_config, request.user_data_text)
    
    # Action 3: Deterministic Evaluation (json-logic-py)
    final_status = evaluate_rules(extracted_data, workflow_config["stages"])
    
    # Determine if it was a positive evaluation or not (just for boolean flag)
    evaluation_result = final_status == "approved"
    
    # Action 4: Auditability
    audit_entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "workflow_name": request.workflow_name,
        "idempotency_key": idempotency_key,
        "extracted_data": extracted_data,
        "rule_evaluated": workflow_config["stages"],
        "result_status": final_status,
        "pass_fail": evaluation_result
    }
    audit_log.append(audit_entry)
    
    # Action 5: State Management
    response_data = {
        "workflow_name": request.workflow_name,
        "status": final_status,
        "extracted_data": extracted_data,
        "evaluation_result": evaluation_result,
        "audit_log_entry": audit_entry
    }
    
    state_store[idempotency_key] = response_data
    
    return ExecuteResponse(**response_data)
