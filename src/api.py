"""
FastAPI backend for AI Mental Health Therapist
Provides REST endpoints for conversation management
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer
from pydantic import BaseModel
from typing import List, Optional, Dict
import uvicorn
import os
from dotenv import load_dotenv

from therapist import AITherapist, SafetyLevel

# Load environment variables
load_dotenv()

app = FastAPI(
    title="AI Mental Health Therapist API",
    description="A safe and empathetic AI therapist for mental health support",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Pydantic models
class ChatMessage(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    safety_level: str
    risk_factors: List[str]
    intervention_needed: bool
    emergency_contacts: List[str]
    session_id: str

class SessionInfo(BaseModel):
    session_id: str
    total_messages: int
    safety_incidents: List[Dict]
    risk_levels: List[str]

# Global therapist instance (in production, use proper session management)
therapist = None

def get_therapist():
    """Get or create therapist instance"""
    global therapist
    if therapist is None:
        # Initialize with appropriate model
        model_name = os.getenv("MODEL_NAME", "microsoft/DialoGPT-medium")
        use_local = os.getenv("USE_LOCAL_MODEL", "true").lower() == "true"
        
        try:
            therapist = AITherapist(model_name=model_name, use_local=use_local)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to initialize therapist: {str(e)}")
    
    return therapist

@app.on_event("startup")
async def startup_event():
    """Initialize therapist on startup"""
    try:
        get_therapist()
    except Exception as e:
        print(f"Warning: Could not initialize therapist on startup: {e}")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "AI Mental Health Therapist API",
        "status": "healthy",
        "version": "1.0.0"
    }

@app.post("/chat", response_model=ChatResponse)
async def chat(
    chat_message: ChatMessage,
    therapist_instance: AITherapist = Depends(get_therapist)
):
    """
    Send a message to the AI therapist and get a response
    
    Args:
        chat_message: User's message and optional session ID
        
    Returns:
        Therapist's response with safety information
    """
    try:
        # Generate response
        response, safety_check = therapist_instance.generate_response(chat_message.message)
        
        # Create session ID if not provided
        session_id = chat_message.session_id or f"session_{len(therapist_instance.conversation_history)}"
        
        return ChatResponse(
            response=response,
            safety_level=safety_check.level.value,
            risk_factors=safety_check.risk_factors,
            intervention_needed=safety_check.intervention_needed,
            emergency_contacts=safety_check.emergency_contacts,
            session_id=session_id
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating response: {str(e)}")

@app.get("/session/{session_id}", response_model=SessionInfo)
async def get_session_info(
    session_id: str,
    therapist_instance: AITherapist = Depends(get_therapist)
):
    """
    Get information about a specific session
    
    Args:
        session_id: Session identifier
        
    Returns:
        Session information and safety summary
    """
    try:
        summary = therapist_instance.get_conversation_summary()
        
        return SessionInfo(
            session_id=session_id,
            total_messages=summary["total_messages"],
            safety_incidents=summary["safety_incidents"],
            risk_levels=summary["risk_levels"]
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving session info: {str(e)}")

@app.post("/session/{session_id}/reset")
async def reset_session(
    session_id: str,
    therapist_instance: AITherapist = Depends(get_therapist)
):
    """
    Reset a conversation session
    
    Args:
        session_id: Session identifier
    """
    try:
        therapist_instance.reset_conversation()
        return {"message": f"Session {session_id} reset successfully"}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error resetting session: {str(e)}")

@app.get("/models")
async def get_available_models():
    """Get list of available models"""
    return {
        "models": [
            {
                "name": "microsoft/DialoGPT-medium",
                "description": "Medium-sized conversational model, good for local deployment",
                "size": "355M parameters",
                "recommended": True
            },
            {
                "name": "microsoft/DialoGPT-large",
                "description": "Large conversational model, better quality but more resource intensive",
                "size": "774M parameters",
                "recommended": False
            },
            {
                "name": "gpt-4",
                "description": "OpenAI's GPT-4 via API (requires API key)",
                "size": "API-based",
                "recommended": True,
                "requires_api_key": True
            }
        ]
    }

@app.get("/safety-info")
async def get_safety_info():
    """Get information about safety features and crisis resources"""
    return {
        "safety_features": [
            "Real-time crisis keyword detection",
            "Automatic risk assessment",
            "Emergency contact information",
            "Professional intervention recommendations"
        ],
        "crisis_resources": {
            "US": {
                "suicide_prevention": "988",
                "crisis_text": "Text HOME to 741741",
                "emergency": "911"
            },
            "UK": {
                "samaritans": "116 123",
                "emergency": "999"
            }
        },
        "disclaimer": "This AI therapist is not a replacement for professional mental health care. In crisis situations, please contact emergency services or a mental health professional immediately."
    }

if __name__ == "__main__":
    uvicorn.run(
        "api:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )