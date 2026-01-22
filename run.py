#!/usr/bin/env python3
"""
Run script for the disaster monitoring API
"""
import sys
import os
import socket
import signal
import atexit
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from core.main import app
from core.logger import setup_logging
from core.mongo import test_connection
from config.config import FLASK_DEBUG, FLASK_HOST, FLASK_PORT, LOG_LEVEL

def is_port_in_use(port):
    """Check if port is already in use"""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(('127.0.0.1', port))
            return False
        except OSError:
            return True

def find_free_port(start_port=5000, max_attempts=10):
    """Find a free port starting from start_port"""
    for port in range(start_port, start_port + max_attempts):
        if not is_port_in_use(port):
            return port
    return None

def cleanup_handler(signum=None, frame=None):
    """Cleanup handler for graceful shutdown"""
    print("\n⏹️ Application stopping...")
    sys.exit(0)

def main():
    """Main entry point"""
    # Register cleanup handler
    signal.signal(signal.SIGINT, cleanup_handler)
    signal.signal(signal.SIGTERM, cleanup_handler)
    atexit.register(cleanup_handler)
    
    # Create logs directory
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    
    # Setup logging
    setup_logging(LOG_LEVEL, "logs/app.log")
    
    # Test database connection
    if not test_connection():
        print("❌ Database connection failed. Please check your configuration.")
        return 1
    
    print("✅ Database connection successful")
    
    # Find available port
    port_to_use = FLASK_PORT
    if is_port_in_use(FLASK_PORT):
        print(f"⚠️ Port {FLASK_PORT} is in use, finding alternative...")
        port_to_use = find_free_port(FLASK_PORT)
        if port_to_use is None:
            print("❌ No available ports found")
            return 1
        print(f"✅ Using port {port_to_use} instead")
    
    print(f"🚀 Starting Flask application on http://{FLASK_HOST}:{port_to_use}")
    print("📍 Available endpoints:")
    print("   GET /health - Health check")
    print("   GET /fetch_socials - Fetch disaster data")
    
    try:
        app.run(debug=False, host=FLASK_HOST, port=port_to_use, use_reloader=False, threaded=True)
    except KeyboardInterrupt:
        print("\n⏹️ Application stopped by user")
        return 0
    except Exception as e:
        print(f"❌ Failed to start application: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())