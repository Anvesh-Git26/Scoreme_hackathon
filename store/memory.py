# In-memory dictionaries for state and storage
from typing import Dict, List, Any

# Map workflow_name to WorkflowConfig (as dict)
configs: Dict[str, dict] = {}

# List of audit log dictionaries
audit_log: List[Dict[str, Any]] = []

# Map Idempotency-Key to Final State (dict)
state_store: Dict[str, dict] = {}

def clear_all_stores():
    """Utility to clear all in-memory stores (e.g., for testing)."""
    configs.clear()
    audit_log.clear()
    state_store.clear()
