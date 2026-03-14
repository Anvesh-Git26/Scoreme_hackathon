from fastapi import FastAPI
from routers import admin_router, execute_router

app = FastAPI(
    title="Configurable Workflow Decision Platform",
    description="A hybrid Agentic + Deterministic architecture using json-logic-py",
    version="1.0.0"
)

app.include_router(admin_router, prefix="/admin", tags=["Admin"])
app.include_router(execute_router, prefix="/api", tags=["Execution"])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Configurable Workflow Decision Platform"}
