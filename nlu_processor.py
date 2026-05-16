"""
Natural Language Understanding (NLU) Processor
Handles intent detection and entity extraction
"""

import spacy
import logging
from typing import Tuple, Dict, Any
import re

logger = logging.getLogger(__name__)

class NLUProcessor:
    """Process natural language and extract intent and entities"""
    
    def __init__(self):
        """Initialize NLU components"""
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            logger.warning("Spacy model not found. Download with: python -m spacy download en_core_web_sm")
            self.nlp = None
        
        # Intent patterns
        self.intent_patterns = {
            'reminder': r'remind|reminder|remember',
            'time': r'what time|current time|time is',
            'navigate': r'navigate|directions|go to|route',
            'control': r'control|turn|switch|light|fan|ac',
            'pay': r'pay|send|transfer|money',
            'search': r'search|find|look for|google',
            'weather': r'weather|temperature|rain|forecast',
            'news': r'news|headline|breaking',
            'finance': r'stock|crypto|price|market',
            'music': r'play|music|song|album',
            'lights': r'lights|brightness|lamp',
            'question': r'what|how|why|when|where|who',
        }
        
        # Entity types
        self.entity_patterns = {
            'location': r'\b(lagos|abuja|kano|yoruba|ibadan|benin|etc)\b',
            'time': r'\b(today|tomorrow|next week|at \d{1,2}:\d{2}|in \d+ (hours|minutes))\b',
            'amount': r'\b₦?(\d+(?:,\d{3})*(?:\.\d{2})?)\b|\b(\w+) naira\b',
            'recipient': r'to ([A-Za-z\s]+)',
            'device': r'\b(lights|fan|ac|tv|speaker|door|camera)\b',
            'action': r'\b(on|off|up|down|play|pause|stop)\b',
            'currency': r'naira|dollars|pounds|cedis',
        }
        
        logger.info("NLUProcessor initialized")
    
    def parse(self, text: str) -> Tuple[str, Dict[str, Any]]:
        """
        Parse user input and extract intent and entities
        
        Args:
            text (str): User input
            
        Returns:
            Tuple: (intent, entities)
        """
        try:
            # Clean text
            text = text.lower().strip()
            
            # Detect intent
            intent = self._detect_intent(text)
            
            # Extract entities
            entities = self._extract_entities(text, intent)
            
            logger.info(f"Parse result - Intent: {intent}, Entities: {entities}")
            return intent, entities
        
        except Exception as e:
            logger.error(f"NLU parse error: {e}")
            return 'question', {}
    
    def _detect_intent(self, text: str) -> str:
        """
        Detect intent from text
        
        Args:
            text (str): User input
            
        Returns:
            str: Intent name
        """
        try:
            for intent, pattern in self.intent_patterns.items():
                if re.search(pattern, text, re.IGNORECASE):
                    return intent
            
            return 'question'
        
        except Exception as e:
            logger.error(f"Intent detection error: {e}")
            return 'question'
    
    def _extract_entities(self, text: str, intent: str) -> Dict[str, Any]:
        """
        Extract entities from text
        
        Args:
            text (str): User input
            intent (str): Detected intent
            
        Returns:
            dict: Extracted entities
        """
        try:
            entities = {}
            
            # Extract location
            location_match = re.search(self.entity_patterns['location'], text, re.IGNORECASE)
            if location_match:
                entities['location'] = location_match.group(1)
            
            # Extract time
            time_match = re.search(self.entity_patterns['time'], text, re.IGNORECASE)
            if time_match:
                entities['time'] = time_match.group(1)
            
            # Extract amount
            amount_match = re.search(self.entity_patterns['amount'], text, re.IGNORECASE)
            if amount_match:
                amount = amount_match.group(1) or amount_match.group(2)
                entities['amount'] = amount
            
            # Extract recipient
            recipient_match = re.search(self.entity_patterns['recipient'], text, re.IGNORECASE)
            if recipient_match:
                entities['recipient'] = recipient_match.group(1)
            
            # Extract device
            device_match = re.search(self.entity_patterns['device'], text, re.IGNORECASE)
            if device_match:
                entities['device'] = device_match.group(1)
            
            # Extract action
            action_match = re.search(self.entity_patterns['action'], text, re.IGNORECASE)
            if action_match:
                entities['action'] = action_match.group(1)
            
            # Extract query for search
            if intent in ['search', 'question']:
                entities['query'] = text
            
            # Extract task for reminders
            if intent == 'reminder':
                # Remove reminder keywords
                task = re.sub(r'remind(er)? me to |remember to ', '', text, flags=re.IGNORECASE)
                entities['task'] = task
            
            return entities
        
        except Exception as e:
            logger.error(f"Entity extraction error: {e}")
            return {}
    
    def extract_sentiment(self, text: str) -> Tuple[str, float]:
        """
        Extract sentiment from text
        
        Args:
            text (str): User input
            
        Returns:
            Tuple: (sentiment, confidence)
        """
        try:
            from textblob import TextBlob
            
            blob = TextBlob(text)
            polarity = blob.sentiment.polarity
            
            if polarity > 0.1:
                sentiment = 'positive'
            elif polarity < -0.1:
                sentiment = 'negative'
            else:
                sentiment = 'neutral'
            
            confidence = abs(polarity)
            return sentiment, confidence
        
        except ImportError:
            logger.warning("TextBlob not installed")
            return 'neutral', 0.5
        except Exception as e:
            logger.error(f"Sentiment extraction error: {e}")
            return 'neutral', 0.5
    
    def tokenize(self, text: str) -> list:
        """
        Tokenize text into words
        
        Args:
            text (str): Input text
            
        Returns:
            list: List of tokens
        """
        try:
            if self.nlp:
                doc = self.nlp(text)
                return [token.text for token in doc]
            else:
                return text.split()
        except Exception as e:
            logger.error(f"Tokenization error: {e}")
            return text.split()
    
    def extract_named_entities(self, text: str) -> Dict[str, list]:
        """
        Extract named entities using spaCy NER
        
        Args:
            text (str): Input text
            
        Returns:
            dict: Named entities by type
        """
        try:
            if not self.nlp:
                return {}
            
            doc = self.nlp(text)
            entities_dict = {}
            
            for ent in doc.ents:
                if ent.label_ not in entities_dict:
                    entities_dict[ent.label_] = []
                entities_dict[ent.label_].append(ent.text)
            
            return entities_dict
        
        except Exception as e:
            logger.error(f"NER error: {e}")
            return {}
    
    def is_multi_turn(self, text: str, context: list) -> bool:
        """
        Check if text is continuation of multi-turn conversation
        
        Args:
            text (str): User input
            context (list): Conversation history
            
        Returns:
            bool: True if multi-turn
        """
        try:
            # Check for pronouns and implicit references
            pronouns = ['it', 'that', 'this', 'they', 'them', 'he', 'she']
            has_pronoun = any(pronoun in text.lower() for pronoun in pronouns)
            
            # Check for incomplete sentences
            has_incomplete = text.endswith(('?', ',')) or len(text.split()) < 3
            
            return has_pronoun and has_incomplete and len(context) > 0
        
        except Exception as e:
            logger.error(f"Multi-turn check error: {e}")
            return False

class ContextualNLU(NLUProcessor):
    """NLU with contextual awareness"""
    
    def parse_with_context(self, text: str, conversation_history: list) -> Tuple[str, Dict[str, Any]]:
        """
        Parse with conversation context
        
        Args:
            text (str): User input
            conversation_history (list): Previous messages
            
        Returns:
            Tuple: (intent, entities)
        """
        try:
            intent, entities = self.parse(text)
            
            # Use context to refine understanding
            if self.is_multi_turn(text, conversation_history):
                # Enhance entities with context
                if conversation_history:
                    last_message = conversation_history[-1]
                    # Add contextual entities from previous message
            
            return intent, entities
        
        except Exception as e:
            logger.error(f"Contextual parse error: {e}")
            return self.parse(text)
