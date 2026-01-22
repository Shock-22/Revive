"""
Data validation utilities for the disaster monitoring API
"""
from datetime import datetime
import re
from core.logger import get_logger

logger = get_logger(__name__)

def validate_disaster_data(data):
    """
    Validate disaster data dictionary
    
    Args:
        data (dict): Disaster data to validate
        
    Returns:
        tuple: (is_valid, cleaned_data, errors)
    """
    if not isinstance(data, dict):
        return False, None, ["Data must be a dictionary"]
    
    errors = []
    cleaned_data = {}
    
    # Required fields
    required_fields = ['location', 'disaster_type', 'news_source', 'data', 'severity']
    
    for field in required_fields:
        if field not in data:
            errors.append(f"Missing required field: {field}")
        else:
            cleaned_data[field] = str(data[field]).strip()
    
    # Validate severity
    if 'severity' in cleaned_data:
        valid_severities = ['low', 'medium', 'high']
        if cleaned_data['severity'].lower() not in valid_severities:
            cleaned_data['severity'] = 'medium'
            logger.warning(f"Invalid severity '{data.get('severity')}', defaulting to 'medium'")
    
    # Validate timestamp if present
    if 'timestamp' in data:
        cleaned_data['timestamp'] = validate_timestamp(data['timestamp'])
    
    # Validate coordinates if present
    if 'coordinates' in data and data['coordinates']:
        cleaned_data['coordinates'] = validate_coordinates(data['coordinates'])
    
    is_valid = len(errors) == 0
    return is_valid, cleaned_data if is_valid else None, errors

def validate_timestamp(timestamp):
    """Validate and standardize timestamp"""
    if not timestamp:
        return None
    
    try:
        # Try parsing different timestamp formats
        formats = [
            '%Y-%m-%d %H:%M:%S',
            '%Y-%m-%dT%H:%M:%S.%fZ',
            '%Y-%m-%d %H:%M:%S IST',
            '%Y-%m-%d'
        ]
        
        for fmt in formats:
            try:
                dt = datetime.strptime(str(timestamp), fmt)
                return dt.strftime('%Y-%m-%d %H:%M:%S')
            except ValueError:
                continue
        
        logger.warning(f"Could not parse timestamp: {timestamp}")
        return str(timestamp)
        
    except Exception as e:
        logger.error(f"Error validating timestamp: {e}")
        return str(timestamp)

def validate_coordinates(coordinates):
    """Validate coordinate data"""
    if not isinstance(coordinates, dict):
        return None
    
    try:
        lat = float(coordinates.get('lat', 0))
        lng = float(coordinates.get('lng', 0))
        
        # Basic coordinate validation
        if -90 <= lat <= 90 and -180 <= lng <= 180:
            return {'lat': lat, 'lng': lng}
        else:
            logger.warning(f"Invalid coordinates: lat={lat}, lng={lng}")
            return None
            
    except (ValueError, TypeError):
        logger.warning(f"Could not parse coordinates: {coordinates}")
        return None

def sanitize_text(text, max_length=500):
    """Sanitize text input"""
    if not text:
        return ""
    
    # Remove excessive whitespace
    text = re.sub(r'\s+', ' ', str(text)).strip()
    
    # Truncate if too long
    if len(text) > max_length:
        text = text[:max_length] + "..."
    
    return text

def validate_location(location):
    """Validate location string"""
    if not location or location.strip() in ['-', '', 'unknown']:
        return None
    
    # Basic location validation
    location = sanitize_text(location, 100)
    
    # Remove common prefixes/suffixes that might cause issues
    location = re.sub(r'^(near|around|close to)\s+', '', location, flags=re.IGNORECASE)
    
    return location if location else None