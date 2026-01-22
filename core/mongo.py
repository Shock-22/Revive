from pymongo import MongoClient
from pymongo.errors import PyMongoError, DuplicateKeyError
import json
from core.logger import get_logger
from config.config import MONGODB_URI, DATABASE_NAME, COLLECTION_NAME
from core.dict_coordinates import add_coordinates_to_disaster_info

logger = get_logger(__name__)

# Global client instance for connection reuse
_client = None

def get_mongo_client():
    """Get MongoDB client with connection reuse"""
    global _client
    if _client is None:
        try:
            _client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=5000)
            # Test connection
            _client.admin.command('ping')
            logger.info("MongoDB connection established successfully")
        except PyMongoError as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            raise
    return _client

def upload_to_mongo(data, database_name=DATABASE_NAME, collection_name=COLLECTION_NAME):
    """
    Upload disaster data to MongoDB with improved error handling
    
    Args:
        data (dict): Disaster data to upload
        database_name (str): Database name
        collection_name (str): Collection name
        
    Returns:
        int: Number of documents actually inserted
    """
    if not data or not isinstance(data, dict):
        print(f"❌ Invalid data provided for upload: {data}")
        return 0
    
    try:
        client = get_mongo_client()
        db = client[database_name]
        collection = db[collection_name]
        
        # Handle location splitting and coordinate addition
        locations = _parse_locations(data.get('location', ''))
        
        if not locations:
            print(f"⚠️  No valid locations found in: {data.get('location', 'N/A')}")
            return 0
        
        upload_count = 0
        for location in locations:
            try:
                document = data.copy()
                document['location'] = location.strip()
                
                # Skip non-disaster data
                if document.get('disaster_type') == '-':
                    print(f"⏭️  Skipping non-disaster data for location: {location}")
                    continue
                
                # Add coordinates if possible
                try:
                    document = add_coordinates_to_disaster_info(document)
                except Exception as e:
                    print(f"⚠️  Failed to add coordinates for {location}: {str(e)[:50]}...")
                    # Continue without coordinates
                
                # Check for existing similar document to avoid duplicates
                existing = collection.find_one({
                    'location': document['location'],
                    'data': document['data'],
                    'timestamp': document.get('timestamp')
                })
                
                if existing:
                    print(f"🔄 Duplicate found for {location}, skipping")
                    continue
                
                # Insert document
                result = collection.insert_one(document)
                upload_count += 1
                print(f"✅ Uploaded: {document['disaster_type']} in {location}")
                
            except DuplicateKeyError:
                print(f"🔄 Duplicate document for {location}, skipping")
            except PyMongoError as e:
                print(f"❌ Database error for {location}: {str(e)[:50]}...")
        
        if upload_count > 0:
            print(f"📊 Successfully uploaded {upload_count} documents to MongoDB")
        
        return upload_count
        
    except Exception as e:
        print(f"❌ Failed to upload to MongoDB: {str(e)}")
        return 0

def _parse_locations(location_string):
    """Parse location string into individual locations"""
    if not location_string:
        return []
    
    # Split by comma and clean up
    locations = [loc.strip() for loc in location_string.split(',') if loc.strip()]
    return [loc for loc in locations if loc and loc != '-']

def test_connection():
    """Test MongoDB connection"""
    try:
        client = get_mongo_client()
        client.admin.command('ping')
        logger.info("MongoDB connection test successful")
        return True
    except Exception as e:
        logger.error(f"MongoDB connection test failed: {e}")
        return False
