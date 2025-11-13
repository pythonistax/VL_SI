# SI_DEPREC_playwright.py
# Playwright script for SmartImpact CRM Sales By Gateway data fetching

import os
import time
import logging
import zipfile
from datetime import datetime
from playwright.sync_api import Playwright, sync_playwright
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('si_deprec_playwright.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Configuration
DOWNLOAD_DIR = os.getcwd()
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Credentials
USERNAME = "DepRec"
PASSWORD = "Manuel123$$"

# Browser configuration
BROWSER_ARGS = [
    '--disable-dev-shm-usage',
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--disable-gpu',
    '--disable-software-rasterizer',
    '--disable-extensions',
    '--disable-default-apps',
    '--disable-sync',
    '--disable-translate',
    '--hide-scrollbars',
    '--metrics-recording-only',
    '--mute-audio',
    '--no-first-run',
    '--safebrowsing-disable-auto-update'
]

def Playwright_SI_Sales_By_Gateway(playwright: Playwright) -> None:
    """
    Fetches Sales By Gateway report from SmartImpact CRM
    Saves file as Sales_By_Gateway.csv in current directory
    """
    max_retries = 3
    retry_delay = 5  # seconds

    zip_filename = "dashboard_sales_by_gateway.zip"
    csv_filename = "Sales_By_Gateway.csv"
    zip_path = os.path.join(DOWNLOAD_DIR, zip_filename)
    final_csv_path = os.path.join(DOWNLOAD_DIR, csv_filename)

    for attempt in range(1, max_retries + 1):
        browser = None
        context = None
        try:
            logger.info(f"🟢 Attempt {attempt}: Starting SmartImpact Playwright automation...")

            # Launch browser
            browser = playwright.chromium.launch(
                headless=False,
                args=BROWSER_ARGS
            )
            context = browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                accept_downloads=True
            )
            page = context.new_page()

            # Set timeouts
            page.set_default_timeout(60000)
            page.set_default_navigation_timeout(60000)

            # Navigate to login page
            logger.info("Navigating to SmartImpact login page...")
            page.goto(
                "https://smartimpactllc.sticky.io/admin/login.php?url=%2Fadmin%2Freports%2Findex.php%3Fd%3DSales%2BBy%2BGateway",
                wait_until="networkidle",
                timeout=60000
            )

            # Login with retry mechanism
            login_success = False
            for login_attempt in range(3):
                try:
                    logger.info(f"Login attempt {login_attempt + 1}...")

                    # Fill username (simulate typing)
                    page.get_by_placeholder("Username").click()
                    page.wait_for_timeout(500)
                    page.get_by_placeholder("Username").fill(USERNAME, timeout=10000)
                    page.wait_for_timeout(300)

                    # Fill password (simulate typing)
                    page.get_by_placeholder("Password").click()
                    page.wait_for_timeout(500)
                    page.get_by_placeholder("Password").fill(PASSWORD, timeout=10000)
                    page.wait_for_timeout(300)

                    # Click login button
                    page.get_by_role("button", name="Log In →").click()
                    page.wait_for_load_state("networkidle", timeout=30000)

                    login_success = True
                    logger.info("✅ Login successful")
                    break

                except Exception as e:
                    logger.error(f"Login attempt {login_attempt + 1} failed: {e}")
                    if login_attempt < 2:
                        page.reload()
                        time.sleep(2)

            if not login_success:
                raise Exception("Failed to login after multiple attempts")

            # Navigate to Sales By Gateway report
            logger.info("Navigating to Sales By Gateway report...")
            page.get_by_role("link", name=" Sales By Gateway UPDATED").click()
            page.wait_for_load_state("networkidle", timeout=30000)

            # Wait for iframe to load
            logger.info("Waiting for report iframe to load...")
            page.wait_for_selector("#js-looker-iframe", state="visible", timeout=30000)
            time.sleep(5)  # Extra wait for report data to fully load

            # Wait for report content inside iframe to be ready
            iframe = page.frame_locator("#js-looker-iframe")
            logger.info("Waiting for report content to fully load...")
            iframe.get_by_role("button", name="Dashboard actions").wait_for(state="visible", timeout=30000)
            time.sleep(3)  # Additional wait for report data

            # Click Dashboard actions
            logger.info("Opening Dashboard actions menu...")
            iframe.get_by_role("button", name="Dashboard actions").click()
            page.wait_for_timeout(2000)

            # Click Download option
            logger.info("Selecting Download option...")
            iframe.get_by_role("menuitem", name="Download alt⇧D").click()
            page.wait_for_timeout(2000)

            # Select CSV format - click dropdown
            logger.info("Opening Format dropdown...")
            iframe.get_by_placeholder("Format").click()
            page.wait_for_timeout(1000)

            # Click CSV option multiple times until it sticks
            logger.info("Selecting CSV format (pressing until it disappears)...")
            for i in range(3):
                try:
                    iframe.get_by_role("option", name="CSV").click(timeout=2000)
                    page.wait_for_timeout(500)
                    logger.info(f"CSV click #{i+1}")
                except:
                    logger.info(f"CSV option disappeared after {i+1} click(s)")
                    break

            page.wait_for_timeout(2000)

            # Click Download button - this will trigger the download
            logger.info("Clicking Download button...")
            with page.expect_download(timeout=60000) as download_info:
                iframe.get_by_role("button", name="Download").click()

            # Save the downloaded file (it's a ZIP)
            download = download_info.value
            download.save_as(zip_path)
            logger.info(f"✅ Downloaded ZIP file: {zip_path}")

            # Extract CSV from ZIP
            logger.info("Extracting CSV from ZIP file...")
            try:
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    # List all files in the ZIP
                    file_list = zip_ref.namelist()
                    logger.info(f"Files in ZIP: {file_list}")

                    # Find the CSV file (usually the first/only file)
                    csv_file_in_zip = None
                    for file in file_list:
                        if file.endswith('.csv'):
                            csv_file_in_zip = file
                            break

                    if not csv_file_in_zip:
                        # If no .csv extension, try the first file
                        csv_file_in_zip = file_list[0]

                    logger.info(f"Extracting: {csv_file_in_zip}")

                    # Extract and save as Sales_By_Gateway.csv
                    with zip_ref.open(csv_file_in_zip) as source:
                        content = source.read()
                        with open(final_csv_path, 'wb') as target:
                            target.write(content)

                logger.info(f"✅ Extracted CSV to: {final_csv_path}")

                # Delete the ZIP file
                os.remove(zip_path)
                logger.info(f"✅ Deleted ZIP file: {zip_path}")

            except Exception as extract_error:
                logger.error(f"Failed to extract ZIP: {extract_error}")
                # Keep the ZIP file for debugging
                logger.warning(f"ZIP file kept for debugging: {zip_path}")
                raise

            # Close browser
            context.close()
            browser.close()

            logger.info("✅ SmartImpact Sales By Gateway fetch completed successfully")
            return  # Success, exit retry loop

        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {str(e)}")

            # Clean up on failure
            if context:
                try:
                    context.close()
                except:
                    pass
            if browser:
                try:
                    browser.close()
                except:
                    pass

            if attempt < max_retries:
                logger.info(f"Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                logger.error("All retry attempts failed")
                raise

def main():
    """Main function to run the Playwright automation"""
    try:
        logger.info("🚀 Starting SmartImpact Sales By Gateway fetch...")
        with sync_playwright() as playwright:
            Playwright_SI_Sales_By_Gateway(playwright)
        logger.info("✅ Process completed successfully")
        return True
    except Exception as e:
        logger.error(f"❌ Process failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    main()