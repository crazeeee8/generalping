# File: run_bot.py

import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# --- V V V --- CONFIGURE YOUR BOT HERE --- V V V ---

# The full website URL you want the bot to open.
TARGET_URL = "https://confluence-engine-v2-0.onrender.com" 

# How many minutes the browser should stay open before closing.
STAY_OPEN_MINUTES = 1

# --- ^ ^ ^ --- END OF CONFIGURATION --- ^ ^ ^ ---


def open_and_close_website():
    """
    Initializes a headless browser, opens a URL, waits for a specified
    duration, and then closes the browser. Designed for a single run.
    """
    print("Setting up Chrome options for the server environment...")
    chrome_options = Options()
    # These options are REQUIRED for running in a headless environment like GitHub Actions
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    
    driver = None  # Initialize driver to None
    try:
        print("Initializing the Chrome WebDriver...")
        driver = webdriver.Chrome(options=chrome_options)
        
        print(f"Navigating to the target URL: {TARGET_URL}")
        driver.get(TARGET_URL)
        
        stay_open_seconds = STAY_OPEN_MINUTES * 60
        print(f"Website opened successfully. Waiting for {STAY_OPEN_MINUTES} minutes...")
        
        # Wait for the specified duration
        time.sleep(stay_open_seconds)
        
    except Exception as e:
        print(f"An error occurred during the process: {e}")
        
    finally:
        # This block ensures the browser closes even if an error occurs
        if driver:
            print("Closing the browser now.")
            driver.quit() # Closes all browser windows and gracefully ends the session

# Main execution block
if __name__ == "__main__":
    print("Bot script started for a single run.")
    open_and_close_website()

    print("Single run has finished.")
