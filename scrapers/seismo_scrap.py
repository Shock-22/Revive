import requests
from bs4 import BeautifulSoup
import json
import os
from core.mongo import upload_to_mongo
from core.logger import get_logger
from config.config import EARTHQUAKE_API_URL, EARTHQUAKE_SEVERITY, EARTHQUAKE_DIR

logger = get_logger(__name__)

def earthquake():
    """
    Scrape earthquake data with improved error handling and logging
    
    Returns:
        list: List of earthquake data dictionaries
    """
    print("🌍 Fetching earthquake data...")
    
    try:
        response = requests.get(EARTHQUAKE_API_URL, timeout=30)
        response.raise_for_status()
        
    except requests.RequestException as e:
        logger.error(f"Failed to fetch earthquake data: {e}")
        return None

    try:
        soup = BeautifulSoup(response.content, "html.parser")
        earthquake_list = soup.find_all("div", class_="eq-list-item", limit=5)
        
        if not earthquake_list:
            logger.warning("No earthquake data found on the page")
            return []
        
        data = []
        sno = 1

        # Extract the required information
        for item in earthquake_list:
            try:
                location = _safe_extract_text(item, "h1", "list-header")
                timestamp = _safe_extract_text(item, "h2", "list-subheader")
                score = _safe_extract_text(item, "span", "list-callout")
                status = _safe_extract_text(item, "aside", "list-aside")
                
                if not all([location, timestamp, score]):
                    logger.warning(f"Missing data in earthquake record {sno}")
                    continue

                # Determine severity based on score
                severity = _determine_severity(score)

                record = {
                    "location": location,
                    "disaster_type": 'earthquake',
                    "news_source": 'seismo.gov.in',
                    "data": f'{score} richter scale earthquake in {location}',
                    "severity": severity,
                    "timestamp": timestamp
                }
                
                # Upload to Mongo with error handling
                try:
                    uploaded = upload_to_mongo(record)
                except Exception as e:
                    print(f"❌ Failed to upload earthquake record {sno}: {str(e)[:30]}...")
                
                data.append({
                    "sno": sno,
                    "location": location,
                    "score": score,
                    "timestamp": timestamp,
                    "status": status,
                })
                sno += 1
                
            except Exception as e:
                logger.error(f"Error processing earthquake record {sno}: {e}")
                continue

        # Export the data to a JSON file
        if data:
            _save_earthquake_data(data)
        
        return data
        
    except Exception as e:
        logger.error(f"Error parsing earthquake data: {e}")
        return None

def _safe_extract_text(item, tag, class_name):
    """Safely extract text from HTML element"""
    try:
        element = item.find(tag, class_=class_name)
        return element.text.strip() if element else None
    except Exception as e:
        logger.warning(f"Failed to extract {tag}.{class_name}: {e}")
        return None

def _determine_severity(score_str):
    """Determine earthquake severity based on magnitude"""
    try:
        magnitude = float(score_str)
        for severity, threshold in EARTHQUAKE_SEVERITY.items():
            if magnitude <= threshold:
                return severity
        return 'high'
    except (ValueError, TypeError):
        logger.warning(f"Invalid magnitude score: {score_str}")
        return 'unknown'

def _save_earthquake_data(data):
    """Save earthquake data to JSON file"""
    try:
        output_path = EARTHQUAKE_DIR / "eq_data.json"
        output_path.parent.mkdir(exist_ok=True)
        
        with open(output_path, "w") as json_file:
            json.dump(data, json_file, indent=4)
            
        logger.info(f"Earthquake data saved to {output_path}")
        
    except Exception as e:
        logger.error(f"Failed to save earthquake data: {e}")

if __name__ == "__main__":
    earthquake()
