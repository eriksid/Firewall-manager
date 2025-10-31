from fastapi import FastAPI
from .routers import rules

app = FastAPI(title="Firewall Manager API", version="1.0.0")
app.include_router(rules.router, prefix="/v1/rules", tags=["rules"])


@app.get("/health")
def health():
    return {"status": "ok"}
