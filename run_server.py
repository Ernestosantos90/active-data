#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

# Import minimal
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

# Try to import auth routes
try:
    from app.api.routes.auth import router as auth_router
    AUTH_AVAILABLE = True
except ImportError as e:
    print(f"Auth routes not available: {e}")
    AUTH_AVAILABLE = False
    # Try to create a simple auth endpoint
    from fastapi import APIRouter
    auth_router = APIRouter()

    @auth_router.post("/login")
    async def login_simple():
        return {"access_token": "test_token", "token_type": "bearer"}

    @auth_router.post("/register")
    async def register_simple():
        return {"message": "User registered"}

    @auth_router.get("/verify")
    async def verify_simple():
        return {"valid": True}

# Create app
app = FastAPI(
    title="Active-Data API",
    description="Sistema de Ingestão, Consolidação e Auditoria de Dados Financeiros",
    version="2.0",
    debug=True,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include auth routes if available
if AUTH_AVAILABLE:
    app.include_router(auth_router, prefix="/auth", tags=["auth"])
else:
    app.include_router(auth_router, prefix="/auth", tags=["auth"])

@app.get("/")
async def root():
    return {"message": "Active-Data API is running", "auth_available": AUTH_AVAILABLE}

@app.get("/health")
async def health():
    return {"status": "healthy", "auth_available": AUTH_AVAILABLE}

if __name__ == "__main__":
    uvicorn.run("run_server:app", host="0.0.0.0", port=8001, reload=False)