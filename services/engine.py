from json_logic import jsonLogic
from typing import Dict, Any

def evaluate_rules(data: Dict[str, Any], stages: Dict[str, Any]) -> str:
    """
    Evaluates the extracted data against the json-logic-py rules.
    Returns the final routing status like 'approved', 'rejected', etc.
    CRITICAL: Uses jsonLogic and not eval() or exec().
    """
    # jsonLogic returns the evaluated value of the rules
    result = jsonLogic(stages, data)
    
    # We expect our logic to return a string status based on our mock configs
    if isinstance(result, str):
        return result
    return str(result)
