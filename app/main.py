from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import chat

from app.routers.upload import router as upload_router


app = FastAPI(
    title="RAG PDF Backend",
    description="FastAPI backend for PDF RAG system",
    version="1.0.0"
)


# Allow React frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register routes
app.include_router(
    upload_router,
    prefix="/api"
)
app.include_router(chat.router)

@app.get("/")
def home():
    return {
        "message": "FastAPI Backend Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

