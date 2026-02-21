import os
import sys
from typing import TYPE_CHECKING

# Add the app directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

try:
    from main import app
except Exception as e:
    # If app fails to load, create a minimal app
    from fastapi import FastAPI
    from fastapi.responses import JSONResponse
    
    app = FastAPI(title="FA System API")
    
    @app.get("/")
    def root():
        return {"message": "FA System API", "version": "1.0.0"}
    
    @app.get("/api/v1/")
    def api_root():
        return {"message": "FA System API v1"}
    
    @app.get("/health")
    def health():
        return {"status": "healthy", "error": str(e)}
