# 🚀 PADI AI - Quick Start Guide

## ⏱️ 5-Minute Setup

### Option 1: Quick Installation (Recommended)

```bash
# 1. Clone repository
git clone https://github.com/yourusername/padi-ai.git
cd padi-ai

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Download Spacy model
python -m spacy download en_core_web_sm

# 5. Setup environment
cp .env.example .env
# Edit .env and add your API keys

# 6. Run PADI
python padi_core.py
```

### Option 2: Docker (Even Faster)

```bash
# Build and run with Docker
docker build -t padi-ai .
docker run -it --env-file .env padi-ai
```

### Option 3: pip Install

```bash
pip install padi-ai
padi
```

---

## 🔑 Essential API Keys (Top 3)

You only need 3 keys to get started:

### 1️⃣ Anthropic API Key (For AI Reasoning)
- Sign up at: https://console.anthropic.com
- Get API key from: https://console.anthropic.com/account/keys
- Free tier available: **No credit card required**
- Add to `.env`: `ANTHROPIC_API_KEY=sk-ant-...`

### 2️⃣ Google API Key (For Web Search)
- Go to: https://console.cloud.google.com
- Create new project
- Enable "Custom Search API"
- Get API key from "Credentials"
- Create free Custom Search Engine at: https://programmablesearchengine.google.com
- Add to `.env`:
  ```
  GOOGLE_API_KEY=AIza...
  GOOGLE_SEARCH_ENGINE_ID=...
  ```
- **Free tier**: 100 queries/day

### 3️⃣ Paystack API Key (For Nigerian Payments)
- Sign up at: https://dashboard.paystack.com
- Go to Settings → API Keys & Webhooks
- Copy "Live Secret Key" (or test key for development)
- Add to `.env`: `PAYSTACK_API_KEY=sk_live_...`
- **Test mode available** - No real transactions needed to test

---

## 🎯 First Run Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with at least `ANTHROPIC_API_KEY`
- [ ] Microphone connected and working
- [ ] Run: `python padi_core.py`

---

## 🗣️ First Voice Command

Once PADI starts:

1. **Listen for**: "PADI is ready. How can I help you today?"
2. **Say**: "Howfar PADI, what time is it?"
3. **Hear**: Response with current time

---

## 🔧 Minimal Configuration

For basic functionality (no payments, no web search):

**.env** (Minimum):
```
ANTHROPIC_API_KEY=your_key_here
```

This enables:
- ✅ Voice interaction
- ✅ Basic Q&A
- ✅ Reminders
- ✅ Smart home (if configured locally)

---

## 📚 Next Steps

### Enable Payments
1. Get Paystack API key
2. Add to `.env`
3. Try: "Hey PADI, send 1000 naira to Chioma"

### Enable Web Search
1. Get Google API key
2. Add to `.env`
3. Try: "Hey PADI, search for Nigerian fintech startups"

### Enable Smart Home
1. Set up MQTT broker (or use cloud service)
2. Add to `.env`:
   ```
   MQTT_BROKER=your_broker_address
   MQTT_PORT=1883
   ```
3. Register devices (see module documentation)

---

## 🆘 Troubleshooting

### "ModuleNotFoundError: No module named 'anthropic'"
```bash
pip install --upgrade anthropic
```

### "ANTHROPIC_API_KEY not found"
```bash
# Check .env file exists
ls -la .env

# Check it has the key
grep ANTHROPIC_API_KEY .env
```

### "No microphone found"
```bash
# Test microphone
python -c "
import speech_recognition as sr
print('Microphones:', sr.Microphone.list_microphone_indexes())
"
```

### "pyttsx3 not working"
```bash
# Reinstall TTS engine
pip uninstall pyttsx3
pip install pyttsx3
```

---

## 🎓 Learning Path

### Beginner (Today)
- Install PADI
- Run basic voice commands
- Check the logs: `tail -f padi.log`

### Intermediate (This Week)
- Configure Paystack for payments
- Set up Google API for web search
- Create custom reminders
- Try different languages

### Advanced (This Month)
- Set up smart home devices
- Deploy to cloud (AWS/Heroku)
- Customize NLU patterns
- Add custom commands

---

## 📖 Documentation Links

- **Full Setup**: See [README.md](README.md)
- **Voice Commands**: Check `padi_core.py` command handlers
- **Custom Commands**: See `modules/nlu_processor.py`
- **Smart Home**: See `modules/smart_home.py`
- **Payments**: See `modules/wallet_system.py`

---

## 💬 Command Examples

```bash
# Voice Interaction
"Howfar PADI, hello" → "Hello! How can I help?"

# Time
"Howfar PADI, what time is it?" → "The current time is..."

# Reminder
"Howfar PADI, remind me to call John" → "Reminder set"

# Payments (requires Paystack key)
"Howfar PADI, send 5000 naira to Chioma" → "Transfer processing..."

# Information (requires Google key)
"Howfar PADI, what's the weather?" → "Temperature: 28°C..."

# Smart Home (requires MQTT)
"Howfar PADI, turn on the lights" → "Turning on the lights"

# Q&A
"Howfar PADI, who is the president of Nigeria?" → "..."

# Exit
"Howfar PADI, exit" → "Goodbye!"
```

---

## 🎉 Congrats!

You now have PADI running! Next:

1. **Try different commands** from the examples above
2. **Add your own API keys** to unlock features
3. **Customize responses** in the module files
4. **Share your experience** on GitHub

---

## ❓ FAQ

**Q: Can I use PADI without internet?**
A: Yes! Basic commands work offline. Web search requires internet.

**Q: Is my data safe?**
A: Yes. Sensitive data is encrypted. No cloud storage without your permission.

**Q: Can I use PADI on my phone?**
A: Not yet. Coming in v2.0. For now, use on PC/Mac/Linux.

**Q: How much do the API keys cost?**
A: Most are free with usage limits. Anthropic, Google, Paystack all have free tiers.

**Q: Can I add my own commands?**
A: Yes! Edit the `commands` dictionary in `padi_core.py`.

---

## 🆘 Need Help?

- **GitHub Issues**: [Report bugs here](https://github.com/yourusername/padi-ai/issues)
- **Discord Community**: [Join our server](https://discord.gg/padi-ai)
- **Email**: support@padiassistant.com

---

**Ready? Let's go! 🚀**

```bash
python padi_core.py
```

Good luck! 🎙️
