#!/usr/bin/env python3
"""
Fixed server startup script
"""

import uvicorn
import sys
import os

# Add current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Set PYTHONPATH environment variable
os.environ['PYTHONPATH'] = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    print("🚀 Starting AI Communication Assistant Server...")
    print("📍 Server will be available at: http://localhost:8000")
    print("📊 API Documentation: http://localhost:8000/docs")
    print("🛑 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=False,  # Disable reload to avoid issues
        log_level="info"
    )
