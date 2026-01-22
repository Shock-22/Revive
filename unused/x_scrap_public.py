import json
import time
from selenium import webdriver
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from bs4 import BeautifulSoup
import os

service = Service("C:\\Program Files\\Driver\\chromedriver.exe")  
driver = webdriver.Chrome(service=service)

COOKIE_FILE = "twitter_cookies.json"

# Log in to X/Twitter
def login_to_twitter(username, password):
    try:
        driver.get("https://x.com/login")
        
        # Wait for the username field to be visible
        username_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[autocomplete="username"]'))
        )
        username_field.send_keys(username)
        username_field.send_keys(Keys.RETURN)
        
        # Wait for the password field to be visible
        password_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[autocomplete="current-password"]'))
        )
        password_field.send_keys(password)
        password_field.send_keys(Keys.RETURN)
        
        # Wait for successful login (e.g., home page loaded)
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="primaryColumn"]'))
        )
        with open(COOKIE_FILE, "w") as cookie_file:
            json.dump(driver.get_cookies(), cookie_file)
        print("Login successful. Cookies saved.")
    except Exception as e:
        print(f"An error occurred during login: {e}")

# Load cookies
def load_cookies():
    if os.path.exists(COOKIE_FILE):
        with open(COOKIE_FILE, "r") as cookie_file:
            cookies = json.load(cookie_file)
        driver.get("https://x.com")
        time.sleep(2)  # Allow initial page load
        for cookie in cookies:
            driver.add_cookie(cookie)
        driver.refresh()
        time.sleep(5)
        print("Session restored using cookies.")
    else:
        print("No cookies found. Please log in manually.")

# Scrape data
def scrape_twitter_data(url, max_tweets=5):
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

                    # user_span = tweet.find("div", {"data-testid": "user"})
                    # user = user_span.text.strip() if user_span else "No text"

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
                except (AttributeError, TypeError, ValueError):
                    continue
            
            # Scroll down to load more tweets
            driver.execute_script("window.scrollBy(0, 1000);")
            time.sleep(3)

        # Save data to JSON
        with open("Public_tweets.json", "w", encoding="utf-8") as file:
            json.dump(tweets_data, file, ensure_ascii=False, indent=4)

        print("Data successfully scraped and saved to Public_tweets.json")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        driver.quit()

def twitter():
    TWITTER_USERNAME = "Matrix_Infin"
    TWITTER_PASSWORD = "Masterinfinity19"

    if os.path.exists(COOKIE_FILE):
        load_cookies()
    else:
        login_to_twitter(TWITTER_USERNAME, TWITTER_PASSWORD)

    scrape_twitter_data("https://x.com/search?q=(Disaster%2C%20OR%20flood%2C%20OR%20rain%2C%20OR%20landslide%2C%20OR%20earthquake%2C%20fengal)%20(%23disaster)%20lang%3Aen%20since%3A2024-12-05%20-filter%3Areplies&src=typed_query&f=top", max_tweets=5)
