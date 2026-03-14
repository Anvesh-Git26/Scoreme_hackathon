import json
import re

def generate_config_mock(text: str) -> dict:
    """
    Simulates an LLM parsing a business policy text and returning a JSON configuration.
    In a real system, this would call GPT-4 or Gemini.
    """
    text_lower = text.lower()
    
    # If the text relates to loan logic
    if "loan" in text_lower or "credit" in text_lower:
        return {
            "workflow_name": "loan_approval_workflow",
            "fields_to_extract": ["credit_score", "income", "loan_amount"],
            "stages": {
                "if": [
                    {"<": [{"var": "credit_score"}, 600]}, "rejected",
                    {"and": [
                        {">=": [{"var": "credit_score"}, 600]},
                        {"<": [{"var": "income"}, 50000]}
                    ]}, "manual_review",
                    "approved"
                ]
            }
        }
    
    # Generic fallback logic
    return {
        "workflow_name": "generic_workflow",
        "fields_to_extract": ["age"],
        "stages": {
            "if": [
                {">=": [{"var": "age"}, 18]}, "approved",
                "rejected"
            ]
        }
    }

def extract_data_mock(workflow_config: dict, user_text: str) -> dict:
    """
    Simulates an LLM reading unstructured user text and extracting the exact fields 
    defined in workflow_config['fields_to_extract'].
    """
    fields = workflow_config.get("fields_to_extract", [])
    extracted = {}
    
    user_text_lower = user_text.lower()
    
    if "credit_score" in fields:
        match = re.search(r"credit score [a-z\s]*(\d+)", user_text_lower)
        if match:
            extracted["credit_score"] = int(match.group(1))
            
    if "income" in fields:
        match = re.search(r"income [a-z\s\$]*(\d+)", user_text_lower)
        if match:
            extracted["income"] = int(match.group(1))
            
    if "loan_amount" in fields:
        match = re.search(r"loan [a-z\s\$]*(\d+)", user_text_lower)
        if match:
            extracted["loan_amount"] = int(match.group(1))

    if "age" in fields:
        match = re.search(r"(\d+) years old", user_text_lower)
        if match:
            extracted["age"] = int(match.group(1))

    # Fill missing fields with defaults for the mock to prevent failures
    for field in fields:
        if field not in extracted:
            extracted[field] = 0
            
    return extracted
