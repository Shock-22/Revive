import json
import time
from selenium import webdriver
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from core.classify import json_convert
from core.mongo import upload_to_mongo
from core.logger import get_logger
from config.config import (
    TWITTER_COOKIE_FILE, TWITTER_ACCOUNTS, MAX_TWEETS_PER_ACCOUNT,
    CHROME_DRIVER_PATH, SELENIUM_TIMEOUT, TWEETS_DIR
)
import os

logger = get_logger(__name__)
logger = get_logger(__name__)

COOKIE_FILE = str(TWITTER_COOKIE_FILE) if TWITTER_COOKIE_FILE.exists() else "config/twitter_cookies1.json"


#log in to X/Twitter
def login_to_twitter(driver, username='Matrix_Infin', password='Masterinfinity19'):
    """Login to Twitter/X with error handling"""
    try:
        logger.info("Attempting to login to Twitter/X")
        driver.get("https://x.com/login")
        
        # Wait for the username field to be visible
        username_field = WebDriverWait(driver, SELENIUM_TIMEOUT).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[autocomplete="username"]'))
        )
        username_field.send_keys(username)
        username_field.send_keys(Keys.RETURN)
        
        # Wait for the password field to be visible
        password_field = WebDriverWait(driver, SELENIUM_TIMEOUT).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[autocomplete="current-password"]'))
        )
        password_field.send_keys(password)
        password_field.send_keys(Keys.RETURN)
        
        # Wait for successful login 
        WebDriverWait(driver, SELENIUM_TIMEOUT).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="primaryColumn"]'))
        )
        
        with open(COOKIE_FILE, "w") as cookie_file:
            json.dump(driver.get_cookies(), cookie_file)
        logger.info("Login successful. Cookies saved.")
        
    except Exception as e:
        logger.error(f"Login failed: {e}")
        raise

# Load cookies
def load_cookies(driver):
    """Load Twitter cookies with error handling"""
    if os.path.exists(COOKIE_FILE):
        try:
            with open(COOKIE_FILE, "r") as cookie_file:
                cookies = json.load(cookie_file)
            
            driver.get("https://x.com")
            time.sleep(2)
            
            for cookie in cookies:
                try:
                    driver.add_cookie(cookie)
                    if "sameSite" in cookie and cookie["sameSite"] == "None":
                        cookie["secure"] = True
                except Exception as e:
                    logger.warning(f"Failed to add cookie: {e}")
                    
            driver.refresh()
            time.sleep(5)
            logger.info("Session restored using cookies.")
            
        except Exception as e:
            logger.error(f"Failed to load cookies: {e}")
            raise
    else:
        logger.warning("No cookies found. Manual login required.")
# To scrape data 
def scrape_twitter_data(driver, url, max_tweets=5):
    try:
        driver.get(url)
        time.sleep(5)  # Allow time for the page to load

        tweets_data = []
        unique_tweets = set()  # To track unique tweet texts and avoid duplicates

        while len(tweets_data) < max_tweets:
            
            soup = BeautifulSoup(driver.page_source, "html.parser")
            tweets = soup.find_all("article", attrs={"data-testid": "tweet"})
            for tweet in tweets:
                if len(tweets_data) >= max_tweets:
                    break
                try:
                    # Extract the tweet text
                    text_span = tweet.find("div", {"data-testid": "tweetText"})
                    text = text_span.text.strip() if text_span else "No text"

                    # Extract the timestamp
                    time_tag = tweet.find("time")
                    raw_timestamp = time_tag["datetime"] if time_tag else "No timestamp"

                    # Convert the timestamp to a standardized format
                    if raw_timestamp != "No timestamp":
                        standardized_timestamp = datetime.strptime(raw_timestamp, "%Y-%m-%dT%H:%M:%S.%fZ").strftime(
                            "%Y-%m-%d %H:%M:%S"
                        )
                    else:
                        standardized_timestamp = "No timestamp"

                    if text not in unique_tweets:
                        unique_tweets.add(text)
                        tweets_data.append({"tweet": text, "timestamp": standardized_timestamp})
                        try:
                            data = json_convert(text)
                            data['timestamp'] = standardized_timestamp
                            upload_to_mongo(data)
                        except Exception as e:
                            print(f"❌ Error processing tweet: {str(e)[:30]}...")

                except (AttributeError, TypeError, ValueError):
                    continue
            
            # Scroll down to load more tweets
            driver.execute_script("window.scrollBy(0, 1000);")
            time.sleep(3)

        # Save data to JSON
        output_dir = "data/tweets"
        os.makedirs(output_dir, exist_ok=True)
        file_path = os.path.join(output_dir, "tweets.json")

        with open("data/tweets/tweets_real.json", "w", encoding="utf-8") as file:
                    json.dump(tweets_data, file, ensure_ascii=False, indent=4)

        print("Data successfully scraped and saved to tweets.json")
        return tweets_data
    except Exception as e:
        print(f"An error occurred: {e}")
        return []
    # Remove finally block - don't quit driver here since it's shared across multiple scrapes


def x_main():
    all_tweets = []
    
    # Suppress Chrome error output to stderr
    import sys
    import os
    
    # Redirect stderr to null to suppress Chrome errors
    devnull = open(os.devnull, 'w')
    old_stderr = sys.stderr
    sys.stderr = devnull
    
    try:
        chrome_options = Options()
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-web-security")
        chrome_options.add_argument("--remote-debugging-port=9222")
        # Suppress all Chrome error messages
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_argument("--disable-logging")
        chrome_options.add_argument("--disable-gpu-logging")
        chrome_options.add_argument("--silent")
        chrome_options.add_argument("--disable-software-rasterizer")
        chrome_options.add_argument("--disable-background-timer-throttling")
        chrome_options.add_argument("--disable-renderer-backgrounding")
        chrome_options.add_argument("--disable-features=TranslateUI")
        chrome_options.add_argument("--disable-ipc-flooding-protection")
        chrome_options.add_experimental_option('excludeSwitches', ['enable-logging'])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        
        # Try to initialize driver without service first
        try:
            driver = webdriver.Chrome(options=chrome_options)
        except Exception as e:
            print(f"Failed to start Chrome without service: {e}")
            # Fallback to service
            service = Service("C:\\Program Files\\Driver\\chromedriver.exe")
            driver = webdriver.Chrome(service=service, options=chrome_options)
        
        if os.path.exists(COOKIE_FILE):
            load_cookies(driver)
        else:
            login_to_twitter(driver)
            
        # Scrape from multiple sources and collect all tweets
        print("Scraping from @Indiametdept...")
        tweets1 = scrape_twitter_data(driver,"https://x.com/Indiametdept", max_tweets=5)
        if tweets1:
            all_tweets.extend(tweets1)
            print(f"Collected {len(tweets1)} tweets from @Indiametdept")
            
        print("Scraping from @Chennai_Rains...")
        tweets2 = scrape_twitter_data(driver,"https://x.com/Chennai_Rains", max_tweets=5)
        if tweets2:
            all_tweets.extend(tweets2)
            print(f"Collected {len(tweets2)} tweets from @Chennai_Rains")
            
        print("Scraping from @IndiaWeather12...")
        tweets3 = scrape_twitter_data(driver,"https://x.com/IndiaWeather12", max_tweets=5)
        if tweets3:
            all_tweets.extend(tweets3)
            print(f"Collected {len(tweets3)} tweets from @IndiaWeather12")
        
        print(f"Total tweets collected: {len(all_tweets)}")
        
        # Close driver after all scraping is done
        try:
            driver.quit()
        except Exception as e:
            print(f"Error closing driver: {e}")
            
        return all_tweets
    except Exception as e:
        print(f"Error in x_main: {e}")
        return []
    finally:
        # Restore stderr
        sys.stderr = old_stderr
        devnull.close()
        



if __name__ == "__main__":
    x_main()