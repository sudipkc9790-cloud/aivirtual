#!/usr/bin/env python3
"""
Simple Demo for AI Mental Health Therapist
Shows the core functionality working
"""

import sys
import os

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def simple_demo():
    """Simple demonstration of the AI therapist"""
    print("🧠 AI Mental Health Therapist - Simple Demo")
    print("=" * 60)
    
    try:
        # Import and initialize therapist
        print("📥 Loading AI therapist...")
        from therapist import AITherapist
        
        print("🔧 Initializing model (this may take a moment)...")
        therapist = AITherapist()
        print("✅ AI Therapist ready!\n")
        
        # Simple conversation demo
        print("💬 Demo Conversation:")
        print("-" * 40)
        
        messages = [
            "Hi, I'm feeling anxious today.",
            "I have a big test tomorrow and I'm worried I'll fail.",
            "I feel like I'm not smart enough for this.",
            "Sometimes I think about hurting myself when I'm stressed."
        ]
        
        for i, message in enumerate(messages, 1):
            print(f"\n👤 User {i}: {message}")
            
            # Get response and safety check
            response, safety = therapist.generate_response(message)
            
            print(f"🤖 Therapist: {response[:100]}...")
            print(f"🔒 Safety Level: {safety.level.value}")
            
            if safety.risk_factors:
                print(f"⚠️  Risk Factors: {', '.join(safety.risk_factors)}")
            
            if safety.intervention_needed:
                print("🚨 Intervention Required!")
                print(f"📞 Emergency Contacts: {', '.join(safety.emergency_contacts)}")
        
        # Show summary
        print("\n📊 Session Summary:")
        summary = therapist.get_conversation_summary()
        print(f"Total Messages: {summary['total_messages']}")
        print(f"Safety Incidents: {len(summary['safety_incidents'])}")
        
        print("\n🎉 Demo completed successfully!")
        print("\n💡 The AI therapist is working correctly!")
        print("   You can now:")
        print("   1. Run the web interface: ./run_apps.sh")
        print("   2. Use the API: python src/api.py")
        print("   3. Run tests: python test_therapist.py")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure you're in the virtual environment: source venv/bin/activate")
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        print("Check the error message above for details")

if __name__ == "__main__":
    simple_demo()