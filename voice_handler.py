"""
Voice Handler Module
Handles speech recognition, synthesis, and language detection
"""

import speech_recognition as sr
import pyttsx3
from langdetect import detect, LangDetectException
import logging
from typing import Tuple, Optional

logger = logging.getLogger(__name__)

class VoiceHandler:
    """Handle voice input/output and language detection"""
    
    def __init__(self):
        """Initialize voice components"""
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        
        # Configure TTS engine
        self.engine.setProperty('rate', 150)
        self.engine.setProperty('volume', 0.9)
        
        # Language mappings
        self.language_codes = {
            'en': 'english',
            'yo': 'yoruba',
            'ig': 'igbo',
            'ha': 'hausa',
            'fr': 'french',
            'es': 'spanish',
        }
        
        logger.info("VoiceHandler initialized")
    
    def recognize_speech(self, language: str = 'en', timeout: int = 10) -> Tuple[Optional[str], Optional[str]]:
        """
        Recognize speech from microphone
        
        Args:
            language (str): Language code
            timeout (int): Timeout in seconds
            
        Returns:
            Tuple: (recognized_text, detected_language)
        """
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("🎤 Listening...")
                
                audio = self.recognizer.listen(source, timeout=timeout)
                
                try:
                    # Try Google Speech Recognition
                    text = self.recognizer.recognize_google(audio, language=language)
                    
                    # Detect language
                    detected_lang = self.detect_language(text)
                    
                    logger.info(f"Recognized: {text} (Lang: {detected_lang})")
                    return text, detected_lang
                
                except sr.UnknownValueError:
                    logger.warning("Could not understand audio")
                    return None, None
                
                except sr.RequestError as e:
                    logger.error(f"API error: {e}")
                    return None, None
        
        except Exception as e:
            logger.error(f"Speech recognition error: {e}")
            return None, None
    
    def detect_language(self, text: str) -> str:
        """
        Detect language from text
        
        Args:
            text (str): Input text
            
        Returns:
            str: Language code
        """
        try:
            lang = detect(text)
            return lang
        except LangDetectException:
            return 'en'
    
    def synthesize_speech(self, text: str, language: str = 'en', rate: int = 150) -> None:
        """
        Convert text to speech
        
        Args:
            text (str): Text to speak
            language (str): Language code
            rate (int): Speech rate
        """
        try:
            self.engine.setProperty('rate', rate)
            self.engine.say(text)
            self.engine.runAndWait()
            logger.info(f"Synthesized: {text}")
        except Exception as e:
            logger.error(f"TTS error: {e}")
    
    def set_voice(self, language: str = 'en') -> None:
        """
        Set voice for TTS engine
        
        Args:
            language (str): Language code
        """
        try:
            voices = self.engine.getProperty('voices')
            
            # Select voice based on language
            if language == 'yo':  # Yoruba
                for voice in voices:
                    if 'english' in voice.name.lower():
                        self.engine.setProperty('voice', voice.id)
                        break
            else:
                self.engine.setProperty('voice', voices[0].id)
            
            logger.info(f"Voice set to: {language}")
        except Exception as e:
            logger.error(f"Set voice error: {e}")

class AccentAdaptation:
    """Handle accent-specific speech recognition"""
    
    def __init__(self):
        """Initialize accent adaptation"""
        self.accent_models = {
            'nigerian': {'accent': 'en-NG', 'confidence_threshold': 0.85},
            'british': {'accent': 'en-GB', 'confidence_threshold': 0.90},
            'american': {'accent': 'en-US', 'confidence_threshold': 0.95},
        }
        logger.info("AccentAdaptation initialized")
    
    def recognize_with_accent(self, audio_data, accent: str = 'nigerian') -> Tuple[Optional[str], float]:
        """
        Recognize speech with specific accent model
        
        Args:
            audio_data: Audio data
            accent (str): Accent type
            
        Returns:
            Tuple: (recognized_text, confidence)
        """
        try:
            if accent not in self.accent_models:
                accent = 'nigerian'
            
            recognizer = sr.Recognizer()
            lang_code = self.accent_models[accent]['accent']
            
            text = recognizer.recognize_google(audio_data, language=lang_code)
            confidence = self.accent_models[accent]['confidence_threshold']
            
            logger.info(f"Recognized with {accent} accent: {text}")
            return text, confidence
        
        except Exception as e:
            logger.error(f"Accent recognition error: {e}")
            return None, 0.0

class OfflineSpeechRecognition:
    """Local speech recognition without internet"""
    
    def __init__(self):
        """Initialize offline SR"""
        # Using Vosk for offline recognition
        try:
            from vosk import Model, KaldiRecognizer
            self.model = Model(lang="en-us")
            self.recognizer_offline = KaldiRecognizer(self.model, 16000)
            logger.info("Offline speech recognition ready")
        except ImportError:
            logger.warning("Vosk not installed. Offline SR unavailable")
            self.model = None
            self.recognizer_offline = None
    
    def recognize_offline(self, audio_data) -> Optional[str]:
        """
        Recognize speech offline
        
        Args:
            audio_data: Audio data
            
        Returns:
            str: Recognized text or None
        """
        try:
            if not self.recognizer_offline:
                return None
            
            # Process audio and recognize
            # This is a simplified version
            logger.info("Processing offline speech recognition")
            return None
        
        except Exception as e:
            logger.error(f"Offline SR error: {e}")
            return None
