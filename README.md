# 🎙️ PADI AI - Nigerian Voice Assistant

> **The Most Complete Nigerian AI Assistant**
> - Voice interaction (English, Yoruba, Igbo, Hausa)
> - Nigerian payments (Paystack, Flutterwave, Stripe)
> - Smart home control (Google Home, Alexa, MQTT)
> - Advanced AI reasoning
> - Offline capability
> - Multi-turn conversations

## 🚀 Features (Google Home + Alexa + More)

### ✅ What PADI Has That Google Home & Alexa Don't:
- **Nigerian Payments**: Send money, pay bills, buy airtime by voice
- **Offline Mode**: Works without internet
- **Deep Nigerian Language Support**: Yoruba, Igbo, Hausa with cultural context
- **Multi-turn Conversations**: Understands context across multiple messages

### ✅ Features Integrated From Google Home & Alexa:
- Voice recognition with Nigerian accent support
- Smart home control (lights, AC, TVs, cameras)
- Real-time web search & information
- Weather, news, and financial updates
- Calendar & reminders
- Multi-user recognition
- AI-powered Q&A
- Task management
- Navigation & directions

---

## 📦 Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Microphone for voice input
- Internet connection (for most features)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/padi-ai.git
cd padi-ai
```

### Step 2: Create Virtual Environment

```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt

# Download Spacy model for NLU
python -m spacy download en_core_web_sm
```

### Step 4: Setup Environment Variables

```bash
# Copy the example env file
cp .env.example .env

# Edit .env with your API keys
nano .env  # or use your preferred editor
```

**Required API Keys:**
- Anthropic API Key (for AI reasoning) - [Get here](https://console.anthropic.com)
- Google API Key & Search Engine ID (for web search) - [Get here](https://console.cloud.google.com)
- Paystack API Key (for payments) - [Get here](https://dashboard.paystack.com)
- Optional: Flutterwave, Stripe, Weather API, News API

### Step 5: Run PADI

```bash
python padi_core.py
```

You should hear: **"PADI is ready. How can I help you today?"**

---

## 🎯 Usage Examples

### Voice Commands

```bash
# Payments (Nigerian-specific)
"Howfar PADI, send 5000 naira to Chioma"
"Howfar PADI, pay my DSTV bill"
"Howfar PADI, buy 2GB airtime for my mum"

# Smart Home
"Howfar PADI, turn on the living room lights"
"Howfar PADI, set the AC to 20 degrees"
"Howfar PADI, play my favorite music"

# Information
"Howfar PADI, what's the weather?"
"Howfar PADI, search for Nigerian startups"
"Howfar PADI, show me the latest news"

# Reminders & Tasks
"Howfar PADI, remind me to call John tomorrow"
"Howfar PADI, add milk to my shopping list"

# Languages
"Howfar PADI, o dá? (Yoruba: How are you?)"
"Howfar PADI, kedu?" (Igbo: How are you?)

# General Q&A
"Howfar PADI, what's the capital of Nigeria?"
"Howfar PADI, how do I cook jollof rice?"
"Howfar PADI, tell me a joke"
```

---

## 🔧 Configuration

### Smart Home Devices

To control smart home devices, register them:

```python
from modules.smart_home import SmartHomeControl

smart_home = SmartHomeControl()

# Register a device
smart_home.register_device(
    device_name="bedroom_lights",
    device_type="lights",
    integration="mqtt",
    metadata={"brightness": 100, "color": "white"}
)

# Control the device
smart_home.control("bedroom_lights", "on")
```

### Payment Configuration

To enable payments:

1. **Get Paystack API Keys**
   - Sign up at https://paystack.com
   - Get your API keys from dashboard
   - Add to `.env`

2. **Test Payment**
   ```bash
   python -c "
   from modules.wallet_system import WalletSystem
   wallet = WalletSystem()
   result = wallet.send_money(500, 'test_recipient', 'paystack')
   print(result)
   "
   ```

---

## 📱 Creating Custom Commands

Add custom commands to PADI:

```python
# In padi_core.py, add to commands dictionary:

def _handle_custom(self, entities, text):
    \"\"\"Handle custom command\"\"\"
    return "Custom command executed!"

# Then register it:
self.commands['custom'] = self._handle_custom
```

---

## 🌍 Nigerian Language Support

PADI automatically detects and responds in multiple languages:

```bash
# English
"What time is it?"  → "The current time is..."

# Yoruba
"Kilo lorun?"  → "Itan naa..."

# Igbo
"Kedu ka ina?"  → "Onwu m nke..."

# Hausa
"Sannu, yaya kaka?"  → "Lafiya lau..."
```

---

## 🔐 Security

### Payment Security
- **Encryption**: AES-256 for sensitive data
- **Authentication**: JWT tokens
- **PCI Compliance**: Integrated payment gateways
- **PIN Verification**: Required for payments (can customize)

### Privacy
- Local data processing where possible
- Encrypted storage of user data
- No data sharing without consent
- Offline mode for sensitive operations

---

## 📊 Troubleshooting

### Issue: "Could not understand audio"

```bash
# Solution: Check microphone
python -c "
import speech_recognition as sr
sr.Microphone().device_index
"
```

### Issue: API Keys Not Working

```bash
# Check .env file is loaded
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print(os.getenv('ANTHROPIC_API_KEY'))"
```

### Issue: MQTT Not Connecting

```bash
# Start MQTT broker (if using local)
mosquitto

# Or use public broker in .env:
MQTT_BROKER=test.mosquitto.org
```

### Issue: Slow Response Time

```bash
# Enable offline mode for faster responses
# Edit padi_core.py:
# self.offline.enable_offline_mode()
```

---

## 📚 Project Structure

```
padi-ai/
├── padi_core.py              # Main application
├── modules/
│   ├── __init__.py           # All supporting modules
│   ├── voice_handler.py      # Speech recognition/synthesis
│   ├── nlu_processor.py      # NLP & intent detection
│   ├── ai_reasoning.py       # LLM integration
│   ├── smart_home.py         # IoT device control
│   ├── wallet_system.py      # Nigerian payments
│   ├── web_search.py         # Real-time web search
│   └── ...
├── requirements.txt          # Python dependencies
├── .env.example              # Environment template
├── README.md                 # This file
└── padi.log                  # Application logs
```

---

## 🚀 Deployment

### Docker

```bash
# Build Docker image
docker build -t padi-ai .

# Run container
docker run -it --env-file .env padi-ai
```

### Heroku

```bash
# Create Procfile
echo "web: python padi_core.py" > Procfile

# Deploy
heroku create padi-ai
git push heroku main
```

---

## 🔄 Updates & Roadmap

### Version 1.0 (Current)
- ✅ Basic voice interaction
- ✅ Nigerian payments
- ✅ Smart home control
- ✅ Web search
- ✅ Multi-language support

### Version 1.1 (Planned)
- 🔜 Advanced conversation context
- 🔜 Voice authentication
- 🔜 Offline LLM support
- 🔜 Custom voice profiles

### Version 2.0 (Future)
- 🔜 Mobile app (iOS/Android)
- 🔜 Video chat integration
- 🔜 Advanced analytics dashboard
- 🔜 Enterprise features

---

## 🤝 Contributing

We welcome contributions! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Local Development

```bash
# Install dev dependencies
pip install pytest pytest-cov

# Run tests
pytest

# Run with coverage
pytest --cov=modules padi_core.py
```

---

## 📄 License

PADI AI is open source under the MIT License. See LICENSE file for details.

---

## 🙏 Credits

Built with:
- [Anthropic's Claude](https://anthropic.com) for AI reasoning
- [Google APIs](https://developers.google.com) for search and cloud services
- [Paystack](https://paystack.com) for Nigerian payments
- [Flutterwave](https://flutterwave.com) for African payments
- Open source communities

---

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/padi-ai/issues)
- **Email**: support@padiassistant.com
- **Discord**: [Join our community](https://discord.gg/padi-ai)
- **Twitter**: [@PADIAssistant](https://twitter.com/padiassistant)

---

## ⭐ Star Us!

If PADI helps you, please star this repository to show your support!

---

## ⚠️ Disclaimer

PADI AI is provided as-is. While we strive for accuracy, especially with payments:
- Always verify sensitive transactions
- Keep API keys secure
- Test in development before production
- Check local regulations for payment processing

**Happy assisting! 🎙️**
