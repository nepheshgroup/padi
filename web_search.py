"""
Web Search Module
Real-time information retrieval like Google and Alexa
"""

import logging
import os
from typing import Optional, List, Dict, Any
import requests
from datetime import datetime

logger = logging.getLogger(__name__)

class WebSearch:
    """Perform web searches and retrieve real-time information"""
    
    def __init__(self):
        """Initialize web search"""
        self.google_api_key = os.getenv('GOOGLE_API_KEY')
        self.google_search_engine = os.getenv('GOOGLE_SEARCH_ENGINE_ID')
        self.newsapi_key = os.getenv('NEWSAPI_KEY')
        self.weather_api_key = os.getenv('WEATHER_API_KEY')
        self.finance_api_key = os.getenv('FINANCE_API_KEY')
        
        self.base_urls = {
            'google': 'https://www.googleapis.com/customsearch/v1',
            'news': 'https://newsapi.org/v2',
            'weather': 'https://api.openweathermap.org/data/2.5',
            'finance': 'https://api.example.com/v1'  # Use your finance API
        }
        
        logger.info("WebSearch initialized")
    
    def search(self, query: str, num_results: int = 5) -> str:
        """
        Perform web search
        
        Args:
            query (str): Search query
            num_results (int): Number of results
            
        Returns:
            str: Search results summary
        """
        try:
            if not self.google_api_key or not self.google_search_engine:
                return self._search_fallback(query)
            
            params = {
                'q': query,
                'key': self.google_api_key,
                'cx': self.google_search_engine,
                'num': num_results
            }
            
            response = requests.get(self.base_urls['google'], params=params, timeout=10)
            response.raise_for_status()
            
            results = response.json().get('items', [])
            
            if not results:
                return f"No results found for '{query}'"
            
            # Format results
            summary = f"Found {len(results)} results for '{query}':\n"
            for i, result in enumerate(results[:3], 1):
                title = result.get('title', 'No title')
                snippet = result.get('snippet', 'No description')
                summary += f"{i}. {title}\n   {snippet}\n"
            
            logger.info(f"Search completed for: {query}")
            return summary
        
        except requests.exceptions.RequestException as e:
            logger.error(f"Search error: {e}")
            return self._search_fallback(query)
        except Exception as e:
            logger.error(f"Search error: {e}")
            return f"I couldn't search for '{query}'. Please try again."
    
    def _search_fallback(self, query: str) -> str:
        """Fallback search when API unavailable"""
        return f"I couldn't search online for '{query}'. Check your internet connection or API keys."
    
    def get_weather(self, location: str = 'current') -> str:
        """
        Get weather information
        
        Args:
            location (str): Location name or 'current'
            
        Returns:
            str: Weather description
        """
        try:
            if not self.weather_api_key:
                return self._weather_fallback(location)
            
            # Get coordinates for location
            if location == 'current':
                # Use geolocation
                lat, lon = self._get_current_location()
                if not lat:
                    return "I couldn't determine your location."
            else:
                lat, lon = self._geocode_location(location)
                if not lat:
                    return f"I couldn't find location: {location}"
            
            # Get weather data
            params = {
                'lat': lat,
                'lon': lon,
                'appid': self.weather_api_key,
                'units': 'metric'
            }
            
            response = requests.get(
                f"{self.base_urls['weather']}/weather",
                params=params,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            # Format weather
            temp = data['main']['temp']
            description = data['weather'][0]['description']
            humidity = data['main']['humidity']
            
            weather_info = f"Temperature: {temp}°C\nCondition: {description}\nHumidity: {humidity}%"
            logger.info(f"Weather retrieved for: {location}")
            return weather_info
        
        except Exception as e:
            logger.error(f"Weather error: {e}")
            return self._weather_fallback(location)
    
    def _weather_fallback(self, location: str) -> str:
        """Fallback weather info"""
        return f"I couldn't get weather for {location}. Please check your weather API configuration."
    
    def _get_current_location(self) -> tuple:
        """Get current location coordinates"""
        try:
            # This would use geolocation API
            # For now, return default (Lagos, Nigeria)
            return 6.5244, 3.3792
        except Exception as e:
            logger.error(f"Geolocation error: {e}")
            return None, None
    
    def _geocode_location(self, location: str) -> tuple:
        """Convert location name to coordinates"""
        try:
            # Nigerian locations
            locations = {
                'lagos': (6.5244, 3.3792),
                'abuja': (9.0765, 7.3986),
                'kano': (12.0022, 8.6753),
                'ibadan': (7.3956, 3.8952),
                'benin': (6.3350, 5.6037),
                'enugu': (6.4373, 7.5246),
                'port harcourt': (4.7661, 7.0152),
            }
            
            location_lower = location.lower()
            for city, coords in locations.items():
                if city in location_lower:
                    return coords
            
            return None, None
        except Exception as e:
            logger.error(f"Geocoding error: {e}")
            return None, None
    
    def get_news(self, category: str = 'general', country: str = 'ng') -> str:
        """
        Get latest news
        
        Args:
            category (str): News category
            country (str): Country code
            
        Returns:
            str: News headlines
        """
        try:
            if not self.newsapi_key:
                return "News service unavailable. Configure NEWSAPI_KEY."
            
            params = {
                'apiKey': self.newsapi_key,
                'country': country,
                'category': category,
                'pageSize': 5
            }
            
            response = requests.get(
                f"{self.base_urls['news']}/top-headlines",
                params=params,
                timeout=10
            )
            response.raise_for_status()
            articles = response.json().get('articles', [])
            
            if not articles:
                return "No news available."
            
            # Format news
            news_info = f"Top {category} news from {country}:\n"
            for i, article in enumerate(articles[:3], 1):
                title = article.get('title', 'No title')
                source = article.get('source', {}).get('name', 'Unknown')
                news_info += f"{i}. {title}\n   Source: {source}\n"
            
            logger.info(f"News retrieved for: {category}")
            return news_info
        
        except Exception as e:
            logger.error(f"News error: {e}")
            return "I couldn't get news. Please try again."
    
    def get_finance(self, symbol: str) -> str:
        """
        Get financial information
        
        Args:
            symbol (str): Stock symbol or crypto
            
        Returns:
            str: Financial information
        """
        try:
            # Check if cryptocurrency
            crypto_symbols = ['BTC', 'ETH', 'USDT', 'BNB', 'XRP']
            
            if symbol.upper() in crypto_symbols:
                return self._get_crypto_price(symbol)
            else:
                return self._get_stock_price(symbol)
        
        except Exception as e:
            logger.error(f"Finance error: {e}")
            return f"I couldn't get information for {symbol}."
    
    def _get_stock_price(self, symbol: str) -> str:
        """Get stock price"""
        try:
            # This would use a stock API like Alpha Vantage
            return f"Stock: {symbol} - Service temporarily unavailable"
        except Exception as e:
            logger.error(f"Stock price error: {e}")
            return f"I couldn't get stock price for {symbol}."
    
    def _get_crypto_price(self, symbol: str) -> str:
        """Get cryptocurrency price"""
        try:
            # Use CoinGecko or similar free API
            url = f"https://api.coingecko.com/api/v3/simple/price"
            
            params = {
                'ids': symbol.lower(),
                'vs_currencies': 'usd,ngn'
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if symbol.lower() in data:
                prices = data[symbol.lower()]
                usd = prices.get('usd', 'N/A')
                ngn = prices.get('ngn', 'N/A')
                
                return f"{symbol}: ${usd} USD / ₦{ngn} NGN"
            
            return f"I couldn't find {symbol}."
        
        except Exception as e:
            logger.error(f"Crypto price error: {e}")
            return f"I couldn't get price for {symbol}."
    
    def get_directions(self, location: str) -> str:
        """
        Get directions to location
        
        Args:
            location (str): Destination
            
        Returns:
            str: Directions
        """
        try:
            # This would use Google Maps API
            return f"Getting directions to {location}. Please enable navigation."
        except Exception as e:
            logger.error(f"Directions error: {e}")
            return f"I couldn't get directions to {location}."
    
    def search_images(self, query: str) -> List[str]:
        """
        Search for images
        
        Args:
            query (str): Image search query
            
        Returns:
            list: Image URLs
        """
        try:
            if not self.google_api_key:
                return []
            
            params = {
                'q': query,
                'key': self.google_api_key,
                'cx': self.google_search_engine,
                'searchType': 'image',
                'num': 10
            }
            
            response = requests.get(self.base_urls['google'], params=params, timeout=10)
            response.raise_for_status()
            
            results = response.json().get('items', [])
            return [item['link'] for item in results]
        
        except Exception as e:
            logger.error(f"Image search error: {e}")
            return []
    
    def get_trending_topics(self) -> List[str]:
        """Get trending search topics"""
        try:
            # This would use Google Trends API
            return ["Nigerian elections", "Naira exchange rate", "Tech news"]
        except Exception as e:
            logger.error(f"Trending topics error: {e}")
            return []
