from flask import Flask, jsonify
from scrapers.x_scrap import x_main
from scrapers.seismo_scrap import earthquake
from concurrent.futures import ThreadPoolExecutor, as_completed
from core.logger import setup_logging, get_logger
from config.config import FLASK_DEBUG, FLASK_HOST, FLASK_PORT
import sys
import os

# Setup logging
setup_logging("INFO")
logger = get_logger(__name__)

app = Flask(__name__)

@app.route("/fetch_socials", methods=["GET"])
def fetch_socials():
    """Fetch social media and earthquake data concurrently"""
    print("📊 Starting data collection...")
    
    try:
        results = {}
        with ThreadPoolExecutor(max_workers=2) as executor:
            # Submit both tasks asynchronously
            future_x = executor.submit(x_main)
            future_eq = executor.submit(earthquake)

            # Collect results with error handling
            try:
                results["x_data"] = future_x.result(timeout=300)  # 5 minute timeout
                tweet_count = len(results['x_data']) if results['x_data'] else 0
                print(f"🐦 Twitter data collected: {tweet_count} tweets")
            except Exception as e:
                print(f"❌ Twitter collection failed: {str(e)[:50]}...")
                results["x_data"] = []
                
            try:
                results["earthquake_data"] = future_eq.result(timeout=60)  # 1 minute timeout
                eq_count = len(results['earthquake_data']) if results['earthquake_data'] else 0
                print(f"🌍 Earthquake data collected: {eq_count} records")
            except Exception as e:
                print(f"❌ Earthquake collection failed: {str(e)[:50]}...")
                results["earthquake_data"] = []

        # Check if we got any data
        total_records = len(results.get("x_data", [])) + len(results.get("earthquake_data", []))
        
        # Count actual database uploads (this will be more accurate)
        actual_uploads = 0
        
        if total_records == 0:
            print("⚠️  No data collected from any source")
            return jsonify({
                "status": "warning",
                "message": "No data collected from any source",
                "results": results
            }), 200
        
        print(f"✅ Data collection completed!")
        print(f"📊 Total records processed: {total_records}")
        return jsonify({
            "status": "success",
            "message": f"Processed {total_records} records",
            "results": results
        }), 200

    except Exception as e:
        print(f"❌ Server error: {str(e)}")
        return jsonify({
            "status": "error",
            "message": f"Server error: {str(e)}"
        }), 500

@app.route("/health", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "disaster-monitoring-api"
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "status": "error",
        "message": "Endpoint not found"
    }), 404

@app.errorhandler(500)
def internal_error(error):
    logger.error(f"Internal server error: {error}")
    return jsonify({
        "status": "error",
        "message": "Internal server error"
    }), 500

if __name__ == "__main__":
    logger.info(f"Starting Flask application on {FLASK_HOST}:{FLASK_PORT}")
    app.run(debug=FLASK_DEBUG, host=FLASK_HOST, port=FLASK_PORT)
