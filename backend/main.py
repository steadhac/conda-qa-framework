"""
main.py

FastAPI backend for the Conda QA Framework Demo.
Serves a simple Iris classifier model via a REST API.

CORS Configuration:
    CORS (Cross-Origin Resource Sharing) middleware is enabled to allow
    the frontend (running on http://localhost:3000) to communicate with
    this backend API. Without CORS, browsers block cross-origin requests
    for security reasons.

Endpoints:
    POST /predict - Predicts the Iris species from input features.

Error Logging:
    All errors are logged with timestamps to help diagnose issues.

Usage:
    Run with: uvicorn main:app --reload --port 8001

Author: Carolina Steadham
Date: 2026-01-06
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import numpy as np
import joblib
import logging
from datetime import datetime
from contextlib import asynccontextmanager

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Global variables for model and dataset
model = None
iris = None

# Define lifespan event handler FIRST
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler for startup and shutdown."""
    global model, iris
    
    # Startup
    logger.info("=" * 50)
    logger.info("Backend server starting...")
    logger.info(f"Timestamp: {datetime.now()}")
    logger.info("=" * 50)
    
    try:
        logger.info("Loading Iris dataset...")
        iris = load_iris()
        X, y = iris.data, iris.target
        logger.info(f"Dataset loaded: {len(X)} samples")
        
        logger.info("Training RandomForestClassifier...")
        model = RandomForestClassifier(random_state=42)
        model.fit(X, y)
        logger.info("Model training completed")
        
        logger.info("Saving model to iris_model.pkl...")
        joblib.dump(model, "iris_model.pkl")
        logger.info("Model saved successfully")
        logger.info("=" * 50)
        logger.info("✅ Server ready to accept requests!")
        logger.info("=" * 50)
    except Exception as e:
        logger.error(f"Error during model training: {str(e)}", exc_info=True)
        raise
    
    yield  # Server runs here
    
    # Shutdown (optional)
    logger.info("=" * 50)
    logger.info("Backend server shutting down...")
    logger.info("=" * 50)

# Initialize app with lifespan (ONLY ONCE!)
app = FastAPI(lifespan=lifespan)

# Configure CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
logger.info("CORS middleware configured")

# Pydantic models
class IrisRequest(BaseModel):
    """Request model for Iris prediction."""
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

class IrisResponse(BaseModel):
    """Response model for Iris prediction."""
    prediction: int
    class_name: str

# API endpoint
@app.post("/predict", response_model=IrisResponse)
def predict(request: IrisRequest):
    """
    Predict the Iris species from input features.
    
    Args:
        request (IrisRequest): Input features for prediction.
    
    Returns:
        IrisResponse: Predicted class index and class name.
    
    Raises:
        HTTPException: If model is not loaded or prediction fails.
    """
    if model is None or iris is None:
        logger.error("Model not loaded!")
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        logger.debug(f"Prediction request received: {request}")
        features = np.array([[
            request.sepal_length, 
            request.sepal_width, 
            request.petal_length, 
            request.petal_width
        ]])
        pred = model.predict(features)[0]
        class_name = iris.target_names[pred]
        logger.info(f"Prediction: {class_name} (class {pred})")
        return IrisResponse(prediction=int(pred), class_name=class_name)
    except Exception as e:
        logger.error(f"Error during prediction: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def root():
    """Health check endpoint."""
    return {
        "message": "Conda QA Framework Demo API",
        "status": "running",
        "model_loaded": model is not None,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)