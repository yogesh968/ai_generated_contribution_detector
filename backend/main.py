from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.api.router import api_router
from backend.config import DEBUG, HOST, PORT

app = FastAPI(
    title="AI Contribution Detector",
    description="Detect AI-generated code contributions in GitHub repositories.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ── CORS (allow frontend dev server) ─────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Mount all API routes ──────────────────────────────────────────────────────
app.include_router(api_router, prefix="/api")


@app.get("/")
def root():
    return {
        "service": "AI Contribution Detector",
        "docs": "/docs",
        "health": "/api/health"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host=HOST, port=PORT, reload=DEBUG)
