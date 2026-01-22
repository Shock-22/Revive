from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import time
import os
import requests
from selenium.webdriver.chrome.options import Options

def setup_chrome_download():
    # Configure Chrome options for headless download
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Set download directory
    download_dir = os.path.join(os.getcwd(), "downloads")
    os.makedirs(download_dir, exist_ok=True)
    
    # Chrome preferences for download
    chrome_options.add_experimental_option("prefs", {
        "download.default_directory": download_dir,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
        "plugins.plugins_disabled": ["Chrome PDF Viewer"],
        "download.extensions_to_open": "pdf"
    })
    
    return chrome_options, download_dir

def download_pdf_alternative(pdf_url, download_dir):
    """Alternative download method using requests"""
    try:
        # Ensure download directory exists
        os.makedirs(download_dir, exist_ok=True)
        
        # Send a GET request to download the PDF
        response = requests.get(pdf_url, stream=True)
        
        # Generate a filename (you might want to extract a meaningful name)
        filename = os.path.join(download_dir, f"weather_warning_{int(time.time())}.pdf")
        
        # Write the content to a file
        with open(filename, 'wb') as file:
            for chunk in response.iter_content(chunk_size=8192):
                file.write(chunk)
        
        print(f"PDF downloaded successfully to {filename}")
        return filename
    except Exception as e:
        print(f"Error downloading PDF with requests: {e}")
        return None

def download_pdf_selenium(pdf_url):
    # Setup Chrome options
    chrome_options, download_dir = setup_chrome_download()
    
    # Path to your chromedriver executable
    service_path = r'C:\Program Files\Driver\chromedriver.exe'
    
    # Initialize the WebDriver
    driver = webdriver.Chrome(executable_path=service_path, options=chrome_options)
    
    try:
        # Navigate to the PDF URL
        driver.get(pdf_url)
        
        # Wait for the PDF to load (adjust timeout as needed)
        time.sleep(10)
        
        # Check for downloaded files
        downloaded_files = os.listdir(download_dir)
        
        # If no file was downloaded automatically
        if not downloaded_files:
            # Try different download triggers
            try:
                # Try to find and click a download button if exists
                download_button = driver.find_elements(By.XPATH, "//button[contains(text(), 'Download') or contains(@class, 'download')]")
                if download_button:
                    download_button[0].click()
                    time.sleep(5)
            except:
                # If no download button, try JavaScript methods
                try:
                    # Try to trigger download via JavaScript
                    driver.execute_script("document.querySelector('a').click();")
                    time.sleep(5)
                except:
                    pass
        
        # Check again for downloaded files
        downloaded_files = os.listdir(download_dir)
        
        if downloaded_files:
            print("PDF Downloaded successfully!")
            print("Downloaded file(s):", downloaded_files)
            return os.path.join(download_dir, downloaded_files[0])
        else:
            print("Failed to download PDF via Selenium")
            return None
    
    except Exception as e:
        print(f"An error occurred during PDF download with Selenium: {e}")
        return None
    
    finally:
        driver.quit()

def main():
    # Setup Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    
    # Path to your chromedriver executable
    service_path = r'C:\Program Files\Driver\chromedriver.exe'
    driver = webdriver.Chrome(executable_path=service_path, options=chrome_options)

    try:
        # Open the website
        driver.get("https://ndem.nrsc.gov.in/#/")

        # Wait for the "Explore" button to be present and clickable
        wait = WebDriverWait(driver, 30)
        explore_button = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//mat-icon[contains(@class, 'mat-icon')]"))
        )
        print("Explore button found. Clicking...")
        explore_button.click()

        # Wait for the "Disaster News" section to load completely
        time.sleep(5)  # Adjust based on loading time

        # Get the page source and parse it with BeautifulSoup
        page_source = driver.page_source
        soup = BeautifulSoup(page_source, "html.parser")

        # Locate all anchor tags with PDF links
        pdf_links = [a["href"] for a in soup.find_all("a", href=True) if a["href"].endswith(".pdf")]

        # Check if there are at least 2 PDF links
        if len(pdf_links) >= 2:
            # Get the 2nd PDF link (Weather Warnings)
            weather_warning_link = pdf_links[1]
            
            # If it's a relative URL, construct the full URL
            if not weather_warning_link.startswith('http'):
                base_url = "https://ndem.nrsc.gov.in"
                weather_warning_link = f"{base_url}{weather_warning_link}"
            
            print("Weather warnings link:", weather_warning_link)
            
            # Try Selenium download first
            downloaded_file = download_pdf_selenium(weather_warning_link)
            
            # If Selenium fails, try requests download
            if not downloaded_file:
                _, download_dir = setup_chrome_download()
                downloaded_file = download_pdf_alternative(weather_warning_link, download_dir)
            
        else:
            print("Not enough PDF links found on the page.")

    except Exception as e:
        print(f"An error occurred: {e}")
        # Print the full traceback for more details
        import traceback
        traceback.print_exc()

    finally:
        driver.quit()

if __name__ == "__main__":
    main()