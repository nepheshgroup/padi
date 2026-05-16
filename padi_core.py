"""
PADI AI - Main Core Application
Integrates all features from Google Home, Alexa, and more
Nigerian-focused AI Assistant with payments, smart home, AI reasoning, etc.
"""

import speech_recognition as sr
import pyttsx3
import threading
import logging
from datetime import datetime
from dotenv import load_dotenv
import os
import json

# Import PADI modules
from modules.voice_handler import VoiceHandler
from modules.nlu_processor import NLUProcessor
from modules.smart_home import SmartHomeControl
from modules.wallet_system import WalletSystem
from modules.ai_reasoning import AIReasoning
from modules.web_search import WebSearch
from modules.memory_manager import MemoryManager
from modules.multi_user import MultiUserManager
from modules.offline_mode import OfflineMode
from modules.security import SecurityManager
from modules.conversation_manager import ConversationManager

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('padi.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class PADI:
    """
    PADI AI - Personal Assistant with Deep Integration
    Combines Google Home, Alexa, and Nigerian-specific features
    """
    
    def __init__(self):
        """Initialize PADI with all modules"""
        load_dotenv()
        
        logger.info("🚀 Initializing PADI AI...")
        
        # Core speech components
        self.voice_handler = VoiceHandler()
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        
        # Processing modules
        self.nlu = NLUProcessor()
        self.ai_reasoning = AIReasoning()
        self.web_search = WebSearch()
        self.conversation_manager = ConversationManager()
        
        # Integration modules
        self.smart_home = SmartHomeControl()
        self.wallet = WalletSystem()
        self.memory = MemoryManager()
        self.multi_user = MultiUserManager()
        self.offline = OfflineMode()
        self.security = SecurityManager()
        
        # State management
        self.is_listening = False
        self.current_user = None
        self.conversation_history = []
        self.wake_word = "howfar padi"  # Nigerian greeting
        self.running = True
        
        # Command mappings
        self.commands = {
            "reminder": self._handle_reminder,
            "time": self._handle_time,
            "navigate": self._handle_navigation,
            "control": self._handle_smart_home,
            "pay": self._handle_payment,
            "send": self._handle_payment,
            "search": self._handle_search,
            "weather": self._handle_weather,
            "news": self._handle_news,
            "finance": self._handle_finance,
            "smart": self._handle_smart_home,
            "music": self._handle_music,
            "lights": self._handle_lights,
            "question": self._handle_qa,
        }
        
        logger.info("✅ PADI initialized successfully")
        self.speak("PADI is ready. How can I help you today?")
    
    def speak(self, text, language='en'):
        """
        Convert text to speech with language support
        
        Args:
            text (str): Text to speak
            language (str): Language code (en, yo, ig, ha, etc.)
        """
        try:
            logger.info(f"Speaking: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            logger.error(f"Speech error: {e}")
    
    def listen(self, timeout=10):
        """
        Listen for user voice input with timeout
        
        Args:
            timeout (int): Listening timeout in seconds
            
        Returns:
            str: Recognized text or empty string
        """
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.2)
                print("🎤 Listening...")
                
                try:
                    audio = self.recognizer.listen(source, timeout=timeout)
                    text = self.recognizer.recognize_google(audio)
                    logger.info(f"Recognized: {text}")
                    return text.lower()
                
                except sr.UnknownValueError:
                    logger.warning("Could not understand audio")
                    self.speak("Sorry, I didn't catch that. Can you repeat?")
                    return ""
                
                except sr.RequestError as e:
                    logger.error(f"API error: {e}")
                    # Fall back to offline mode
                    if self.offline.is_online():
                        self.speak("I'm having trouble with the internet. Let me work offline.")
                    return ""
        
        except Exception as e:
            logger.error(f"Listen error: {e}")
            return ""
    
    def detect_wake_word(self, text):
        """
        Detect wake word in text
        
        Args:
            text (str): Input text
            
        Returns:
            bool: True if wake word detected
        """
        return self.wake_word in text
    
    def identify_user(self, audio_data=None):
        """
        Identify user based on voice biometrics
        
        Args:
            audio_data: Voice data for identification
            
        Returns:
            str: User ID or None
        """
        try:
            user = self.multi_user.identify_speaker(audio_data)
            if user:
                self.current_user = user
                logger.info(f"User identified: {user}")
                return user
            return None
        except Exception as e:
            logger.error(f"User identification error: {e}")
            return None
    
    def process_command(self, text):
        """
        Process user command with NLU
        
        Args:
            text (str): User input
            
        Returns:
            str: Response text
        """
        try:
            # Enhance conversation history
            self.conversation_history.append({"role": "user", "content": text})
            
            # Parse intent and entities
            intent, entities = self.nlu.parse(text)
            logger.info(f"Intent: {intent}, Entities: {entities}")
            
            # Execute command based on intent
            response = self._execute_intent(intent, entities, text)
            
            # Add to conversation history
            self.conversation_history.append({"role": "assistant", "content": response})
            
            # Save to memory
            self.memory.add_interaction(self.current_user, text, response)
            
            return response
        
        except Exception as e:
            logger.error(f"Command processing error: {e}")
            return "I encountered an error processing that request."
    
    def _execute_intent(self, intent, entities, text):
        """
        Execute command based on intent
        
        Args:
            intent (str): Detected intent
            entities (dict): Extracted entities
            text (str): Original text
            
        Returns:
            str: Response
        """
        try:
            # Check if command exists
            if intent in self.commands:
                return self.commands[intent](entities, text)
            
            # Fall back to AI reasoning
            return self.ai_reasoning.answer(
                text, 
                conversation_history=self.conversation_history,
                user_context=self.memory.get_user_context(self.current_user)
            )
        
        except Exception as e:
            logger.error(f"Intent execution error: {e}")
            return "I'm not sure how to handle that."
    
    # Command handlers
    def _handle_reminder(self, entities, text):
        """Handle reminder creation"""
        try:
            time = entities.get('time', 'later')
            task = entities.get('task', text)
            
            # Save reminder
            self.memory.add_reminder(self.current_user, task, time)
            response = f"Reminder set for {time} to {task}"
            logger.info(f"Reminder created: {response}")
            return response
        except Exception as e:
            logger.error(f"Reminder error: {e}")
            return "I couldn't set that reminder."
    
    def _handle_time(self, entities, text):
        """Handle time queries"""
        current_time = datetime.now().strftime("%H:%M")
        return f"The current time is {current_time}"
    
    def _handle_navigation(self, entities, text):
        """Handle navigation requests"""
        try:
            location = entities.get('location', '')
            if not location:
                return "Where would you like to go?"
            
            directions = self.web_search.get_directions(location)
            return directions or f"I'm getting directions to {location}"
        except Exception as e:
            logger.error(f"Navigation error: {e}")
            return "I couldn't get directions."
    
    def _handle_smart_home(self, entities, text):
        """Handle smart home control"""
        try:
            device = entities.get('device', '')
            action = entities.get('action', '')
            
            if not device or not action:
                return "Which device and what action?"
            
            result = self.smart_home.control(device, action)
            return result or f"Turning {action} the {device}"
        except Exception as e:
            logger.error(f"Smart home error: {e}")
            return "I couldn't control that device."
    
    def _handle_payment(self, entities, text):
        """Handle payment transactions"""
        try:
            amount = entities.get('amount', 0)
            recipient = entities.get('recipient', '')
            gateway = entities.get('gateway', 'paystack')
            
            if not amount or not recipient:
                return "Please specify amount and recipient."
            
            # Verify user authentication
            if not self.security.verify_payment_auth(self.current_user):
                return "Please authenticate for payment."
            
            result = self.wallet.send_money(amount, recipient, gateway)
            return result
        except Exception as e:
            logger.error(f"Payment error: {e}")
            return "Payment failed. Please try again."
    
    def _handle_search(self, entities, text):
        """Handle web search"""
        try:
            query = entities.get('query', text)
            results = self.web_search.search(query)
            return results or f"No results found for {query}"
        except Exception as e:
            logger.error(f"Search error: {e}")
            return "I couldn't search for that."
    
    def _handle_weather(self, entities, text):
        """Handle weather queries"""
        try:
            location = entities.get('location', 'current')
            weather = self.web_search.get_weather(location)
            return weather or "I couldn't get weather information."
        except Exception as e:
            logger.error(f"Weather error: {e}")
            return "Weather service unavailable."
    
    def _handle_news(self, entities, text):
        """Handle news queries"""
        try:
            category = entities.get('category', 'general')
            news = self.web_search.get_news(category)
            return news or "No news available."
        except Exception as e:
            logger.error(f"News error: {e}")
            return "News service unavailable."
    
    def _handle_finance(self, entities, text):
        """Handle finance queries"""
        try:
            symbol = entities.get('symbol', '')
            info = self.web_search.get_finance(symbol)
            return info or "I couldn't get that information."
        except Exception as e:
            logger.error(f"Finance error: {e}")
            return "Finance service unavailable."
    
    def _handle_music(self, entities, text):
        """Handle music control"""
        try:
            action = entities.get('action', 'play')
            song = entities.get('song', '')
            
            result = self.smart_home.control('music_system', action)
            return result or f"{action}ing music"
        except Exception as e:
            logger.error(f"Music error: {e}")
            return "I couldn't control music."
    
    def _handle_lights(self, entities, text):
        """Handle lights control"""
        try:
            action = entities.get('action', 'on')
            room = entities.get('room', 'all')
            
            result = self.smart_home.control(f'{room}_lights', action)
            return result or f"Turning {action} the {room} lights"
        except Exception as e:
            logger.error(f"Lights error: {e}")
            return "I couldn't control the lights."
    
    def _handle_qa(self, entities, text):
        """Handle general Q&A with AI reasoning"""
        try:
            response = self.ai_reasoning.answer(
                text,
                conversation_history=self.conversation_history
            )
            return response
        except Exception as e:
            logger.error(f"Q&A error: {e}")
            return "I'm not sure about that."
    
    def run(self):
        """Main loop - continuously listen and process commands"""
        logger.info("🎯 PADI starting main loop...")
        
        try:
            while self.running:
                # Listen for wake word
                user_input = self.listen()
                
                if not user_input:
                    continue
                
                # Check for wake word
                if self.detect_wake_word(user_input):
                    # Remove wake word
                    command = user_input.replace(self.wake_word, "").strip()
                    
                    # Process command
                    if command:
                        response = self.process_command(command)
                        self.speak(response)
                
                # Check for exit command
                if "exit" in user_input or "stop" in user_input or "quit" in user_input:
                    self.speak("Goodbye!")
                    self.running = False
        
        except KeyboardInterrupt:
            logger.info("PADI shutting down...")
            self.speak("Goodbye!")
            self.running = False
        except Exception as e:
            logger.error(f"Main loop error: {e}")
            self.running = False

def main():
    """Entry point"""
    padi = PADI()
    padi.run()

if __name__ == "__main__":
    main()
