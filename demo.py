#!/usr/bin/env python3
"""
Demo script for AI Mental Health Therapist
Shows the system in action with various conversation examples
"""

import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from therapist import AITherapist

def demo_conversation():
    """Demonstrate a therapeutic conversation"""
    print("🧠 AI Mental Health Therapist - Live Demo")
    print("=" * 60)
    
    # Initialize therapist
    print("Initializing AI therapist...")
    therapist = AITherapist()
    print("✅ Therapist ready!\n")
    
    # Demo conversation
    conversation = [
        "Hi, I'm feeling really anxious today.",
        "I have a big presentation tomorrow and I can't stop worrying about it.",
        "What if I mess up and everyone thinks I'm incompetent?",
        "I've been having trouble sleeping because of the stress.",
        "Sometimes I feel like I'm not good enough for this job.",
        "I'm just feeling really overwhelmed with everything right now."
    ]
    
    print("💬 Starting therapeutic conversation...\n")
    
    for i, user_message in enumerate(conversation, 1):
        print(f"👤 User: {user_message}")
        
        # Get AI response
        response, safety_check = therapist.generate_response(user_message)
        
        print(f"🤖 Therapist: {response}")
        print(f"🔒 Safety Level: {safety_check.level.value}")
        
        if safety_check.risk_factors:
            print(f"⚠️  Risk Factors: {', '.join(safety_check.risk_factors)}")
        
        print("-" * 60)
    
    # Show conversation summary
    print("\n📊 Conversation Summary:")
    summary = therapist.get_conversation_summary()
    print(f"Total Messages: {summary['total_messages']}")
    print(f"Safety Incidents: {len(summary['safety_incidents'])}")
    
    if summary['safety_incidents']:
        print("\n🚨 Safety Incidents Detected:")
        for incident in summary['safety_incidents']:
            print(f"  - {incident['safety_level']}: {incident['user'][:50]}...")

def demo_crisis_detection():
    """Demonstrate crisis detection capabilities"""
    print("\n🚨 Crisis Detection Demo")
    print("=" * 60)
    
    therapist = AITherapist()
    
    crisis_examples = [
        ("I'm feeling a bit sad today", "Normal sadness"),
        ("I feel overwhelmed and hopeless", "Elevated risk"),
        ("I want to hurt myself", "Crisis situation"),
        ("I want to kill myself tonight", "Emergency situation")
    ]
    
    for message, description in crisis_examples:
        print(f"\n📝 {description}:")
        print(f"User: {message}")
        
        safety_check = therapist.analyze_safety(message)
        print(f"Safety Level: {safety_check.level.value}")
        print(f"Intervention Needed: {safety_check.intervention_needed}")
        
        if safety_check.emergency_contacts:
            print(f"Emergency Contacts: {', '.join(safety_check.emergency_contacts)}")

def main():
    """Run the demo"""
    try:
        demo_conversation()
        demo_crisis_detection()
        
        print("\n🎉 Demo completed successfully!")
        print("\n💡 To use the web interface:")
        print("1. Streamlit Frontend: http://localhost:8501")
        print("2. FastAPI Backend: http://localhost:8000")
        print("3. API Documentation: http://localhost:8000/docs")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        print("Make sure the virtual environment is activated and dependencies are installed.")

if __name__ == "__main__":
    main()