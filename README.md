# Configurable Workflow Decision Platform

A hybrid Agentic + Deterministic workflow decision architecture designed for high configurability and explainability. Built with Python and FastAPI for a hackathon.

## Architecture Highlights
- **Agentic Configuration**: Uses an LLM to interpret plain-text business policies and convert them into a structured JSON workflow format.
- **Deterministic Execution**: Evaluates incoming data purely through `json-logic-qubit` (a robust Python 3 fork of json-logic) to guarantee 100% deterministic, auditable decisions without dangerous `eval()` blocks.
- **Idempotency**: Prevents duplicate executions natively using the `Idempotency-Key` header, returning cached workflow states securely.
- **Auditable**: Every execution generates a tamper-evident audit log including timestamps, evaluated rules, extracted data, and the final deterministic result.

## Tech Stack
- **Framework**: FastAPI (Pydantic for validation)
- **Logic Engine**: `json-logic-qubit`
- **State/Audit**: In-memory dictionaries (easily replaceable with SQLite or Redis)

## Getting Started

### Prerequisites
- Python 3.9+

### Installation
1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd scoreme_hackaton
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
Start the FastAPI server:
```bash
uvicorn main:app --reload
```
The application will be accessible at http://127.0.0.1:8000. Interactive API documentation is available at http://127.0.0.1:8000/docs.

## API Usage

### 1. Configure a Workflow
**POST** `/admin/configure`
Create a new workflow based on a plain-text policy.

**Request:**
```json
{
  "policy_text": "We need a loan approval policy"
}
```

### 2. Execute a Workflow
**POST** `/api/execute`
Run user data against a configured workflow. Ensure to include the `Idempotency-Key` header.

**Headers:**
`Idempotency-Key: unique-request-id-123`

**Request:**
```json
{
  "workflow_name": "loan_approval_workflow",
  "user_data_text": "My credit score is 750 and my income is 60000"
}
```

## Testing
To run the integration tests use `pytest`:
```bash
pytest test_app.py -v
```
