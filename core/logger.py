"""
Logging configuration for the disaster monitoring API
"""
import logging
import sys
from pathlib import Path

def setup_logging(level="INFO", log_file=None):
    """
    Set up logging configuration
    
    Args:
        level (str): Logging level (DEBUG, INFO, WARNING, ERROR)
        log_file (str): Path to log file (optional)
    """
    # Create logs directory if it doesn't exist
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(exist_ok=True)
    
    # Configure logging - only to file, not console
    handlers = []
    if log_file:
        handlers.append(logging.FileHandler(log_file))
    else:
        # If no log file, use a null handler to suppress console output
        handlers.append(logging.NullHandler())
    
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=handlers
    )
    
    # Suppress noisy libraries
    logging.getLogger('selenium').setLevel(logging.CRITICAL)
    logging.getLogger('urllib3').setLevel(logging.CRITICAL)
    logging.getLogger('pymongo').setLevel(logging.CRITICAL)
    logging.getLogger('httpx').setLevel(logging.CRITICAL)
    logging.getLogger('werkzeug').setLevel(logging.CRITICAL)
    
    # Disable selenium logging completely
    import os
    os.environ['WDM_LOG_LEVEL'] = '0'

def get_logger(name):
    """Get a logger instance"""
    return logging.getLogger(name)