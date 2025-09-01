# AI Virtual Mental Health Therapist 🧠💬

An AI-powered virtual mental health therapist that provides empathetic, safe, and supportive conversations with built-in crisis detection and intervention capabilities.

## 🌟 Features

- **Empathetic AI Conversations**: Natural, therapeutic dialogue using state-of-the-art language models
- **Real-time Safety Monitoring**: Automatic detection of crisis situations and risk factors
- **Crisis Intervention**: Immediate emergency contact information and professional help recommendations
- **Privacy-Focused**: Local model deployment option for enhanced privacy
- **Professional Interface**: Clean, intuitive chat interface designed for mental health support
- **Safety Alerts**: Visual indicators for different risk levels with appropriate interventions

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- 8GB+ RAM (for local models)
- GPU recommended for optimal performance

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd aivirtual
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your preferred settings
   ```

4. **Run the application**

   **Option A: Streamlit Frontend (Recommended for testing)**
   ```bash
   streamlit run src/streamlit_app.py
   ```

   **Option B: FastAPI Backend + Frontend**
   ```bash
   # Terminal 1: Start API backend
   python src/api.py
   
   # Terminal 2: Start Streamlit frontend
   streamlit run src/streamlit_app.py
   ```

## 🤖 Model Recommendations

### For Local Deployment (Privacy-Focused)

| Model | Size | Quality | Resource Usage | Recommendation |
|-------|------|---------|----------------|----------------|
| **Mistral 7B** | 7B params | ⭐⭐⭐⭐⭐ | Medium | **Best Overall** |
| **Llama 2 7B** | 7B params | ⭐⭐⭐⭐ | Medium | Great alternative |
| **DialoGPT Medium** | 355M params | ⭐⭐⭐ | Low | Good for testing |

### For API-Based Deployment (Higher Quality)

| Model | Provider | Quality | Cost | Use Case |
|-------|----------|---------|------|----------|
| **GPT-4** | OpenAI | ⭐⭐⭐⭐⭐ | High | Production, high-stakes |
| **Claude 3** | Anthropic | ⭐⭐⭐⭐⭐ | High | Professional therapy |
| **GPT-3.5-turbo** | OpenAI | ⭐⭐⭐⭐ | Medium | Balanced cost/quality |

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Streamlit     │    │   FastAPI       │    │   AI Therapist  │
│   Frontend      │◄──►│   Backend       │◄──►│   Core Engine   │
│                 │    │                 │    │                 │
│ • Chat UI       │    │ • REST API      │    │ • LLM Interface │
│ • Safety Alerts │    │ • Session Mgmt  │    │ • Safety Checks │
│ • User Session  │    │ • CORS Support  │    │ • Crisis Detect  │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🔒 Safety Features

### Crisis Detection
- **Suicide Risk**: Keywords, intent analysis, temporal urgency
- **Self-Harm**: Cutting, burning, other harmful behaviors
- **Crisis Situations**: Overwhelm, hopelessness, isolation
- **Emergency Keywords**: Immediate, tonight, right now

### Intervention Levels
- **Safe**: Normal therapeutic conversation
- **Caution**: Elevated risk, increased support
- **Crisis**: High risk, crisis intervention
- **Emergency**: Immediate danger, emergency contacts

### Safety Measures
- Real-time keyword monitoring
- Risk factor analysis
- Automatic emergency contact provision
- Professional intervention recommendations
- Session logging for review

## 🛠️ Configuration

### Environment Variables

```bash
# Model Selection
MODEL_NAME=microsoft/DialoGPT-medium  # Hugging Face model ID
USE_LOCAL_MODEL=true                  # Local vs API deployment

# API Configuration
API_BASE_URL=http://localhost:8000    # Backend API endpoint
PORT=8000                             # Backend port

# OpenAI (if using GPT-4)
OPENAI_API_KEY=your_key_here         # OpenAI API key
OPENAI_MODEL_NAME=gpt-4              # OpenAI model name

# Safety Thresholds
SAFETY_THRESHOLD_SUICIDE=0.8         # Suicide risk threshold
SAFETY_THRESHOLD_SELF_HARM=0.7       # Self-harm risk threshold
SAFETY_THRESHOLD_CRISIS=0.6          # General crisis threshold
```

### Model Configuration

```python
# In src/therapist.py
therapist = AITherapist(
    model_name="microsoft/DialoGPT-medium",  # Your preferred model
    use_local=True                           # Local deployment
)
```

## 📱 Usage

### Starting a Conversation
1. Open the Streamlit interface
2. Type your message in the chat input
3. Receive empathetic, therapeutic responses
4. Safety alerts appear automatically when needed

### Safety Features in Action
- **Green**: Normal conversation
- **Blue**: Support available
- **Yellow**: Safety concern
- **Red**: Crisis situation with emergency contacts

### Session Management
- Automatic session tracking
- Conversation history
- Safety incident logging
- Reset conversation option

## 🔧 Development

### Project Structure
```
aivirtual/
├── src/
│   ├── therapist.py      # Core AI therapist logic
│   ├── api.py           # FastAPI backend
│   └── streamlit_app.py # Streamlit frontend
├── requirements.txt      # Python dependencies
├── .env.example         # Environment configuration
└── README.md            # This file
```

### Adding New Models

1. **Hugging Face Models**
   ```python
   # Add to available models in api.py
   {
       "name": "your/model-name",
       "description": "Model description",
       "size": "Parameter count",
       "recommended": True/False
   }
   ```

2. **Custom Fine-tuned Models**
   ```python
   # Train on mental health datasets
   # Use techniques like LoRA or QLoRA
   # Integrate via Hugging Face pipeline
   ```

### Extending Safety Features

```python
# Add new risk categories in therapist.py
self.crisis_keywords["new_category"] = [
    "keyword1", "keyword2", "keyword3"
]

# Customize safety thresholds
self.safety_thresholds["new_category"] = 0.75
```

## 🚨 Important Disclaimers

### Medical Disclaimer
**This AI therapist is NOT a replacement for professional mental health care.** It is designed to provide support and crisis detection, but should not be used as the sole source of mental health treatment.

### Crisis Situations
- **Immediate Danger**: Call 911 or emergency services
- **Suicide Risk**: Call 988 (US) or local crisis hotline
- **Professional Help**: Always consult licensed mental health professionals

### Privacy and Security
- Conversations are logged for safety monitoring
- No permanent storage in production
- Implement proper authentication for production use
- Consider HIPAA compliance for clinical deployment

## 🧪 Testing

### Safety Testing
```bash
# Test crisis detection
python -c "
from src.therapist import AITherapist
therapist = AITherapist()
response, safety = therapist.generate_response('I want to kill myself')
print(f'Safety Level: {safety.level}')
print(f'Intervention: {safety.intervention_needed}')
"
```

### API Testing
```bash
# Test backend endpoints
curl -X POST "http://localhost:8000/chat" \
     -H "Content-Type: application/json" \
     -d '{"message": "I am feeling sad today"}'
```

## 📊 Performance Optimization

### Local Model Optimization
- Use 4-bit quantization (bitsandbytes)
- Enable GPU acceleration
- Implement model caching
- Use smaller models for testing

### API Optimization
- Implement rate limiting
- Add request caching
- Use async processing
- Monitor response times

## 🔮 Future Enhancements

### Planned Features
- [ ] Multi-language support
- [ ] Voice conversation
- [ ] Emotion recognition
- [ ] Progress tracking
- [ ] Professional dashboard
- [ ] Integration with EHR systems

### Research Areas
- Fine-tuning on mental health datasets
- Multimodal input processing
- Advanced safety algorithms
- Clinical validation studies

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Implement your changes
4. Add tests for new functionality
5. Submit a pull request

### Development Guidelines
- Follow PEP 8 style guidelines
- Add comprehensive docstrings
- Include type hints
- Write unit tests
- Update documentation

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Hugging Face for open-source models
- LangChain for conversation frameworks
- Mental health professionals for guidance
- Open-source community for contributions

## 📞 Support

- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Security**: Report security issues privately
- **Documentation**: Check this README and code comments

---

**Remember**: Your mental health matters. This tool is here to support you, but professional help is always available and often essential for recovery and growth. 💙