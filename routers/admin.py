from fastapi import APIRouter
from models.admin import ConfigureRequest, WorkflowConfig
from services.llm import generate_config_mock
from store.memory import configs

router = APIRouter()

@router.post("/configure", response_model=WorkflowConfig)
def configure_workflow(request: ConfigureRequest):
    """
    Creates a new workflow configuration based on a business owner's plain text policy.
    """
    # 1. Simulate LLM converting text into JSON config
    config_dict = generate_config_mock(request.policy_text)
    
    # 2. Validate the generated dict using Pydantic model
    workflow_config = WorkflowConfig(**config_dict)
    
    # 3. Store the configuration in memory (as dict for easy access)
    configs[workflow_config.workflow_name] = workflow_config.model_dump()
    
    return workflow_config
