"""
AI Reasoning Module
Advanced Q&A using LLMs like Google's Bard and Alexa's reasoning
"""

import os
import logging
from typing import Optional, List, Dict, Any
import anthropic

logger = logging.getLogger(__name__)

class AIReasoning:
    """Handle complex reasoning and knowledge base queries"""
    
    def __init__(self):
        """Initialize AI reasoning with Claude API"""
        self.api_key = os.getenv('ANTHROPIC_API_KEY')
        
        if not self.api_key:
            logger.warning("ANTHROPIC_API_KEY not set. Some features will be limited.")
            self.client = None
        else:
            self.client = anthropic.Anthropic(api_key=self.api_key)
        
        # Nigerian knowledge base
        self.nigerian_knowledge = {
            'capital': 'Abuja',
            'currency': 'Nigerian Naira (₦)',
            'languages': ['English', 'Yoruba', 'Igbo', 'Hausa'],
            'major_cities': ['Lagos', 'Abuja', 'Kano', 'Ibadan', 'Benin City'],
            'population': '223 million (estimated 2023)',
            'neighboring_countries': ['Niger', 'Chad', 'Cameroon', 'Benin'],
        }
        
        logger.info("AIReasoning initialized")
    
    def answer(
        self, 
        question: str, 
        conversation_history: List[Dict] = None,
        user_context: Dict = None
    ) -> str:
        """
        Answer complex questions using LLM reasoning
        
        Args:
            question (str): User question
            conversation_history (list): Previous messages
            user_context (dict): User information
            
        Returns:
            str: Answer
        """
        try:
            if not self.client:
                return self._answer_from_knowledge_base(question, user_context)
            
            # Build prompt with context
            prompt = self._build_reasoning_prompt(
                question, 
                conversation_history, 
                user_context
            )
            
            # Call Claude API
            response = self.client.messages.create(
                model="claude-opus-4-6",
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            
            answer = response.content[0].text
            logger.info(f"AI answer: {answer[:100]}...")
            return answer
        
        except Exception as e:
            logger.error(f"AI reasoning error: {e}")
            return "I'm having trouble with that question. Please try again."
    
    def _build_reasoning_prompt(
        self, 
        question: str, 
        history: List[Dict] = None,
        context: Dict = None
    ) -> str:
        """
        Build prompt for LLM reasoning
        
        Args:
            question (str): User question
            history (list): Conversation history
            context (dict): User context
            
        Returns:
            str: Formatted prompt
        """
        try:
            prompt = f"""You are PADI, a Nigerian AI assistant. Answer the following question in a helpful, clear way.

User Question: {question}

"""
            
            # Add conversation context
            if history and len(history) > 0:
                prompt += "Recent conversation:\n"
                for msg in history[-3:]:  # Last 3 messages
                    role = msg.get('role', 'user')
                    content = msg.get('content', '')
                    prompt += f"{role}: {content}\n"
                prompt += "\n"
            
            # Add user context
            if context:
                prompt += f"User profile: {context}\n\n"
            
            # Add system instructions
            prompt += """IMPORTANT:
- Be concise and practical
- Include Nigerian context where relevant
- If about payments, mention Paystack/Flutterwave
- If about languages, acknowledge Yoruba/Igbo/Hausa
- Be respectful and culturally aware
- Answer in the language the user used"""
            
            return prompt
        
        except Exception as e:
            logger.error(f"Prompt building error: {e}")
            return question
    
    def _answer_from_knowledge_base(
        self, 
        question: str, 
        context: Dict = None
    ) -> str:
        """
        Answer from local knowledge base (fallback)
        
        Args:
            question (str): User question
            context (dict): User context
            
        Returns:
            str: Answer
        """
        try:
            question_lower = question.lower()
            
            # Nigerian facts
            if 'capital' in question_lower:
                return f"The capital of Nigeria is {self.nigerian_knowledge['capital']}"
            
            if 'currency' in question_lower:
                return f"Nigeria's currency is {self.nigerian_knowledge['currency']}"
            
            if 'languages' in question_lower:
                langs = ', '.join(self.nigerian_knowledge['languages'])
                return f"Nigeria's languages include: {langs}"
            
            if 'cities' in question_lower:
                cities = ', '.join(self.nigerian_knowledge['major_cities'])
                return f"Major Nigerian cities: {cities}"
            
            return "I don't have that information in my knowledge base. Please try searching online."
        
        except Exception as e:
            logger.error(f"Knowledge base error: {e}")
            return "I'm having trouble answering that."
    
    def multi_turn_conversation(
        self, 
        messages: List[Dict],
        system_prompt: str = None
    ) -> str:
        """
        Handle multi-turn conversations
        
        Args:
            messages (list): Conversation messages
            system_prompt (str): System prompt
            
        Returns:
            str: Response
        """
        try:
            if not self.client:
                return "I can't handle multi-turn conversations without API access."
            
            if not system_prompt:
                system_prompt = """You are PADI, a Nigerian AI assistant. 
Be helpful, respectful, and provide practical advice."""
            
            response = self.client.messages.create(
                model="claude-opus-4-6",
                max_tokens=1024,
                system=system_prompt,
                messages=messages
            )
            
            return response.content[0].text
        
        except Exception as e:
            logger.error(f"Multi-turn error: {e}")
            return "I encountered an error in the conversation."
    
    def fact_check(self, claim: str) -> Dict[str, Any]:
        """
        Fact-check a claim
        
        Args:
            claim (str): Claim to verify
            
        Returns:
            dict: Fact check result
        """
        try:
            if not self.client:
                return {
                    "claim": claim,
                    "verified": "unknown",
                    "confidence": 0.0
                }
            
            prompt = f"""Fact-check this claim: "{claim}"
            
Provide:
1. Whether it's TRUE, FALSE, or UNCERTAIN
2. Confidence level (0-100%)
3. Brief explanation"""
            
            response = self.client.messages.create(
                model="claude-opus-4-6",
                max_tokens=256,
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )
            
            return {
                "claim": claim,
                "verification": response.content[0].text,
                "timestamp": os.environ.get('CURRENT_TIME', 'unknown')
            }
        
        except Exception as e:
            logger.error(f"Fact-check error: {e}")
            return {
                "claim": claim,
                "verified": "unknown",
                "error": str(e)
            }
    
    def summarize(self, text: str, length: str = "short") -> str:
        """
        Summarize text
        
        Args:
            text (str): Text to summarize
            length (str): "short" or "long"
            
        Returns:
            str: Summary
        """
        try:
            if not self.client:
                return text[:200] + "..."
            
            max_length = 150 if length == "short" else 500
            
            response = self.client.messages.create(
                model="claude-opus-4-6",
                max_tokens=256,
                messages=[
                    {
                        "role": "user",
                        "content": f"Summarize this in {max_length} characters: {text}"
                    }
                ]
            )
            
            return response.content[0].text
        
        except Exception as e:
            logger.error(f"Summarization error: {e}")
            return text
    
    def translate(self, text: str, source_lang: str, target_lang: str) -> str:
        """
        Translate text between languages
        
        Args:
            text (str): Text to translate
            source_lang (str): Source language
            target_lang (str): Target language
            
        Returns:
            str: Translated text
        """
        try:
            if not self.client:
                return text
            
            response = self.client.messages.create(
                model="claude-opus-4-6",
                max_tokens=512,
                messages=[
                    {
                        "role": "user",
                        "content": f"Translate from {source_lang} to {target_lang}: {text}\n\nProvide only the translation."
                    }
                ]
            )
            
            return response.content[0].text.strip()
        
        except Exception as e:
            logger.error(f"Translation error: {e}")
            return text
    
    def generate_response(
        self, 
        context: str, 
        style: str = "conversational",
        length: str = "medium"
    ) -> str:
        """
        Generate contextual response
        
        Args:
            context (str): Context for generation
            style (str): Response style
            length (str): Response length
            
        Returns:
            str: Generated response
        """
        try:
            if not self.client:
                return "I can't generate responses without API access."
            
            response = self.client.messages.create(
                model="claude-opus-4-6",
                max_tokens=512,
                messages=[
                    {
                        "role": "user",
                        "content": f"Generate a {style} response in {length} length about: {context}"
                    }
                ]
            )
            
            return response.content[0].text
        
        except Exception as e:
            logger.error(f"Response generation error: {e}")
            return "I'm having trouble generating a response."
