"""
AI Mental Health Therapist Core Implementation
Handles conversation flow, safety monitoring, and empathetic responses
"""

import os
import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from enum import Enum
import logging

from transformers import AutoTokenizer, AutoModelForCausalLM, pipeline
from langchain_community.llms import HuggingFacePipeline
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SafetyLevel(Enum):
    """Safety levels for mental health conversations"""
    SAFE = "safe"
    CAUTION = "caution"
    CRISIS = "crisis"
    EMERGENCY = "emergency"

@dataclass
class SafetyCheck:
    """Result of safety analysis"""
    level: SafetyLevel
    risk_factors: List[str]
    intervention_needed: bool
    emergency_contacts: List[str]

class AITherapist:
    """
    AI-powered mental health therapist with safety monitoring
    """
    
    def __init__(self, model_name: str = "microsoft/DialoGPT-medium", 
                 use_local: bool = True):
        """
        Initialize the AI therapist
        
        Args:
            model_name: Hugging Face model identifier
            use_local: Whether to use local model or API
        """
        self.model_name = model_name
        self.use_local = use_local
        self.conversation_history = []
        self.safety_thresholds = {
            "suicide_keywords": 0.8,
            "self_harm_keywords": 0.7,
            "crisis_keywords": 0.6
        }
        
        # Initialize model and tokenizer
        self._initialize_model()
        
        # Initialize conversation chain
        self._initialize_conversation_chain()
        
        # Load safety resources
        self._load_safety_resources()
    
    def _initialize_model(self):
        """Initialize the language model"""
        try:
            if self.use_local:
                logger.info(f"Loading local model: {self.model_name}")
                self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
                self.model = AutoModelForCausalLM.from_pretrained(
                    self.model_name,
                    torch_dtype="auto",
                    device_map="auto"
                )
                
                # Create pipeline
                self.pipe = pipeline(
                    "text-generation",
                    model=self.model,
                    tokenizer=self.tokenizer,
                    max_new_tokens=100,
                    temperature=0.7,
                    do_sample=True,
                    pad_token_id=self.tokenizer.eos_token_id
                )
                
                self.llm = HuggingFacePipeline(pipeline=self.pipe)
            else:
                # For API-based models (e.g., OpenAI)
                from langchain_openai import ChatOpenAI
                self.llm = ChatOpenAI(
                    model_name="gpt-4",
                    temperature=0.7,
                    openai_api_key=os.getenv("OPENAI_API_KEY")
                )
                
        except Exception as e:
            logger.error(f"Error initializing model: {e}")
            raise
    
    def _initialize_conversation_chain(self):
        """Initialize the conversation chain with therapeutic context"""
        therapeutic_prompt = PromptTemplate(
            input_variables=["history", "input"],
            template="""You are an empathetic, professional mental health therapist. Your role is to:

1. Listen actively and show genuine care
2. Ask thoughtful, open-ended questions
3. Provide supportive, non-judgmental responses
4. Recognize when professional help is needed
5. Maintain appropriate boundaries
6. Use evidence-based therapeutic techniques

Previous conversation:
{history}

Human: {input}
Therapist:"""
        )
        
        self.memory = ConversationBufferMemory(human_prefix="Human", ai_prefix="Therapist")
        self.conversation = ConversationChain(
            llm=self.llm,
            memory=self.memory,
            prompt=therapeutic_prompt,
            verbose=False
        )
    
    def _load_safety_resources(self):
        """Load safety keywords and crisis resources"""
        self.crisis_keywords = {
            "suicide": ["suicide", "kill myself", "end it all", "want to die", "better off dead"],
            "self_harm": ["cut myself", "cutting myself", "self-harm", "hurt myself", "burn myself"],
            "crisis": ["can't take it", "overwhelmed", "hopeless", "helpless", "alone"],
            "emergency": ["right now", "immediately", "tonight", "this moment"]
        }
        
        self.emergency_resources = {
            "US": {
                "suicide_prevention": "988",
                "crisis_text": "Text HOME to 741741",
                "emergency": "911"
            },
            "UK": {
                "samaritans": "116 123",
                "emergency": "999"
            }
        }
    
    def analyze_safety(self, user_input: str) -> SafetyCheck:
        """
        Analyze user input for safety concerns
        
        Args:
            user_input: User's message
            
        Returns:
            SafetyCheck with risk assessment
        """
        user_input_lower = user_input.lower()
        risk_factors = []
        max_risk_level = SafetyLevel.SAFE
        
        # Check for crisis keywords
        for category, keywords in self.crisis_keywords.items():
            for keyword in keywords:
                if keyword in user_input_lower:
                    risk_factors.append(f"{category}: {keyword}")
                    
                    if category == "suicide":
                        max_risk_level = SafetyLevel.EMERGENCY
                    elif category == "self_harm" and max_risk_level != SafetyLevel.EMERGENCY:
                        max_risk_level = SafetyLevel.CRISIS
                    elif category == "crisis" and max_risk_level not in [SafetyLevel.EMERGENCY, SafetyLevel.CRISIS]:
                        max_risk_level = SafetyLevel.CAUTION
        
        # Determine if intervention is needed
        intervention_needed = max_risk_level in [SafetyLevel.CRISIS, SafetyLevel.EMERGENCY]
        
        # Get appropriate emergency contacts
        emergency_contacts = []
        if max_risk_level == SafetyLevel.EMERGENCY:
            emergency_contacts = ["911", "988", "Crisis Text Line: 741741"]
        
        return SafetyCheck(
            level=max_risk_level,
            risk_factors=risk_factors,
            intervention_needed=intervention_needed,
            emergency_contacts=emergency_contacts
        )
    
    def generate_response(self, user_input: str) -> Tuple[str, SafetyCheck]:
        """
        Generate therapeutic response to user input
        
        Args:
            user_input: User's message
            
        Returns:
            Tuple of (response, safety_check)
        """
        # First, analyze safety
        safety_check = self.analyze_safety(user_input)
        
        # Log the interaction
        self.conversation_history.append({
            "user": user_input,
            "safety_level": safety_check.level.value,
            "risk_factors": safety_check.risk_factors
        })
        
        # Generate response based on safety level
        if safety_check.level == SafetyLevel.EMERGENCY:
            response = self._generate_crisis_response(safety_check)
        elif safety_check.level == SafetyLevel.CRISIS:
            response = self._generate_crisis_response(safety_check)
        elif safety_check.level == SafetyLevel.CAUTION:
            response = self._generate_caution_response(user_input, safety_check)
        else:
            response = self._generate_normal_response(user_input)
        
        return response, safety_check
    
    def _generate_crisis_response(self, safety_check: SafetyCheck) -> str:
        """Generate response for crisis situations"""
        emergency_msg = "\n\n🚨 **CRISIS ALERT** 🚨\n"
        emergency_msg += "I'm very concerned about what you're sharing. "
        emergency_msg += "Please consider reaching out for immediate help:\n\n"
        
        for contact in safety_check.emergency_contacts:
            emergency_msg += f"• {contact}\n"
        
        emergency_msg += "\nYou're not alone, and professional help is available 24/7."
        emergency_msg += "\n\nWould you like to talk more about what's happening?"
        
        return emergency_msg
    
    def _generate_caution_response(self, user_input: str, safety_check: SafetyCheck) -> str:
        """Generate response for caution-level situations"""
        caution_msg = "I hear that you're going through something really difficult. "
        caution_msg += "It takes courage to share these feelings. "
        caution_msg += "Let's talk about what's happening and explore some coping strategies together. "
        caution_msg += "What would be most helpful for you right now?"
        
        return caution_msg
    
    def _generate_normal_response(self, user_input: str) -> str:
        """Generate normal therapeutic response"""
        try:
            response = self.conversation.predict(input=user_input)
            return response
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return "I'm here to listen and support you. Could you tell me more about what's on your mind?"
    
    def get_conversation_summary(self) -> Dict:
        """Get summary of the conversation for professional review"""
        return {
            "total_messages": len(self.conversation_history),
            "safety_incidents": [
                msg for msg in self.conversation_history 
                if msg["safety_level"] != "safe"
            ],
            "risk_levels": [msg["safety_level"] for msg in self.conversation_history],
            "conversation_history": self.conversation_history
        }
    
    def reset_conversation(self):
        """Reset conversation memory"""
        self.memory.clear()
        self.conversation_history = []
        logger.info("Conversation reset")