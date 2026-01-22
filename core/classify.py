import os
from openai import OpenAI
import json
from core.logger import get_logger
from config.config import GROQ_API_KEY, GROQ_BASE_URL, GROQ_MODEL

logger = get_logger(__name__)

# Set up Groq client with configuration
try:
    client = OpenAI(
        api_key=GROQ_API_KEY,
        base_url=GROQ_BASE_URL,
    )
    logger.info("Groq AI client initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize Groq client: {e}")
    client = None

def json_convert(prompt) -> dict:
    """
    Convert text to disaster classification JSON using Groq AI
    
    Args:
        prompt (str): Text to classify
        
    Returns:
        dict: Classified disaster information
    """
    # Input validation
    if not prompt or not isinstance(prompt, str):
        logger.warning("Invalid or empty prompt provided")
        return _get_fallback_response(prompt or "")
    
    # Fallback response template
    fallback_response = _get_fallback_response(prompt)

    if not client:
        logger.error("Groq client not available, using fallback")
        return fallback_response

    try:
        logger.debug(f"Classifying text: {prompt[:100]}...")
        
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are a disaster classification AI. You will analyze text and return ONLY a JSON response with no additional text."
                },
                {
                    "role": "user",
                    "content": _build_classification_prompt(prompt)
                }
            ],
            temperature=0.7,
            max_tokens=1024,
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        
        # Validate and sanitize result
        result = _validate_classification_result(result)
        
        logger.info(f"Successfully classified text as {result.get('disaster_type', 'unknown')} in {result.get('location', 'unknown location')}")
        return result
        
    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse JSON response from Groq API: {e}")
        return fallback_response
    except Exception as e:
        logger.error(f"Error with Groq API: {e}")
        return fallback_response

def _get_fallback_response(prompt: str) -> dict:
    """Generate a fallback response when AI classification fails"""
    return {
        "location": "-",
        "disaster_type": "-",
        "news_source": "twitter",
        "data": prompt[:100] + "..." if len(prompt) > 100 else prompt,
        "severity": "medium"
    }

def _build_classification_prompt(prompt: str) -> str:
    """Build the classification prompt for the AI"""
    return f"""You are given content from social media (Twitter/X) or news channels about disasters. Analyze and classify it.

Generate a JSON with these attributes:
'location', 'disaster_type', 'news_source', 'data', 'severity'

Important guidelines:
- For news_source: Use 'twitter' for Twitter/X posts, or identify the actual news channel if mentioned (like CNN, BBC, etc.)
- For severity: 'low', 'medium', 'high' (high only for deaths/major destruction)
- For disaster_type: earthquake, flood, cyclone, landslide, fire, heatwave, etc.
- If not disaster-related or can't determine, use '-' for that field
- Only the most prominent location if multiple mentioned
- Translate everything to English

Content to analyze: {prompt}"""

def _validate_classification_result(result: dict) -> dict:
    """Validate and sanitize the classification result"""
    required_fields = ['location', 'disaster_type', 'news_source', 'data', 'severity']
    
    # Ensure all required fields exist
    for field in required_fields:
        if field not in result:
            result[field] = '-'
    
    # Ensure news_source is not empty or '-'
    if not result.get('news_source') or result.get('news_source') == '-':
        result['news_source'] = 'twitter'
    
    # Validate severity levels
    valid_severities = ['low', 'medium', 'high']
    if result.get('severity', '').lower() not in valid_severities:
        result['severity'] = 'medium'
    
    return result  
    

