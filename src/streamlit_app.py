"""
Streamlit frontend for AI Mental Health Therapist
Provides an intuitive chat interface for users
"""

import streamlit as st
import requests
import json
import uuid
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
SESSION_ID = str(uuid.uuid4())

def initialize_session():
    """Initialize Streamlit session state"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "session_id" not in st.session_state:
        st.session_state.session_id = SESSION_ID
    if "safety_alerts" not in st.session_state:
        st.session_state.safety_alerts = []

def send_message(message):
    """Send message to API and get response"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/chat",
            json={
                "message": message,
                "session_id": st.session_state.session_id
            },
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"API Error: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        st.error(f"Connection Error: {str(e)}")
        return None

def display_safety_alert(safety_check):
    """Display safety alerts based on risk level"""
    if safety_check["safety_level"] == "emergency":
        st.error("🚨 **CRISIS ALERT** 🚨")
        st.error("This is a crisis situation. Please consider reaching out for immediate help:")
        for contact in safety_check["emergency_contacts"]:
            st.error(f"• {contact}")
        st.error("You're not alone, and professional help is available 24/7.")
        
    elif safety_check["safety_level"] == "crisis":
        st.warning("⚠️ **Safety Concern** ⚠️")
        st.warning("I'm concerned about what you're sharing. Let's talk about this together.")
        
    elif safety_check["safety_level"] == "caution":
        st.info("💙 **Support Available** 💙")
        st.info("I hear you're going through something difficult. I'm here to support you.")

def main():
    """Main Streamlit application"""
    st.set_page_config(
        page_title="AI Mental Health Therapist",
        page_icon="🧠",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize session
    initialize_session()
    
    # Sidebar
    with st.sidebar:
        st.title("🧠 AI Therapist")
        st.markdown("---")
        
        # Session info
        st.subheader("Session Info")
        st.text(f"Session ID: {st.session_state.session_id[:8]}...")
        st.text(f"Messages: {len(st.session_state.messages)}")
        
        # Safety info
        st.subheader("Safety Resources")
        st.markdown("""
        **Emergency Contacts:**
        - **US Suicide Prevention:** 988
        - **Crisis Text Line:** 741741
        - **Emergency:** 911
        
        **UK:**
        - **Samaritans:** 116 123
        - **Emergency:** 999
        """)
        
        # Reset conversation
        if st.button("🔄 Reset Conversation"):
            st.session_state.messages = []
            st.session_state.safety_alerts = []
            st.rerun()
        
        # About
        st.markdown("---")
        st.markdown("""
        **About This AI Therapist:**
        
        This is an AI-powered mental health support tool designed to:
        - Provide empathetic listening
        - Offer supportive responses
        - Detect crisis situations
        - Connect users to resources
        
        **⚠️ Important Disclaimer:**
        This AI is not a replacement for professional mental health care. In crisis situations, please contact emergency services or a mental health professional immediately.
        """)
    
    # Main chat area
    st.title("💬 AI Mental Health Therapist")
    st.markdown("I'm here to listen and support you. How are you feeling today?")
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            
            # Display safety info if available
            if "safety_info" in message:
                display_safety_alert(message["safety_info"])
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat
        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
            "timestamp": datetime.now().isoformat()
        })
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = send_message(prompt)
                
                if response:
                    # Add AI response to chat
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response["response"],
                        "timestamp": datetime.now().isoformat(),
                        "safety_info": {
                            "safety_level": response["safety_level"],
                            "risk_factors": response["risk_factors"],
                            "intervention_needed": response["intervention_needed"],
                            "emergency_contacts": response["emergency_contacts"]
                        }
                    })
                    
                    # Display response
                    st.markdown(response["response"])
                    
                    # Display safety alert if needed
                    if response["safety_level"] != "safe":
                        display_safety_alert(response)
                        
                        # Store safety alert
                        st.session_state.safety_alerts.append({
                            "timestamp": datetime.now().isoformat(),
                            "level": response["safety_level"],
                            "factors": response["risk_factors"]
                        })
                else:
                    st.error("Sorry, I'm having trouble responding right now. Please try again.")
    
    # Footer
    st.markdown("---")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**Privacy Notice:** Your conversations are private and not stored permanently.")
    
    with col2:
        st.markdown("**Safety First:** Crisis detection is active to ensure your wellbeing.")
    
    with col3:
        st.markdown("**Professional Help:** Always available when you need it most.")

if __name__ == "__main__":
    main()