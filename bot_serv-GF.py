import os
import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
from telegram import Update, Bot
from telegram.ext import (
    Application,
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters
)
from telegram.ext import ConversationHandler
from pathlib import Path
import shutil
import sys
import logging
from typing import Any
import papermill as pm
import re
import pytz
import datetime
import zipfile
import tempfile
import glob
import time
import asyncio
import numpy as np
import pandas as pd
from datetime import datetime
from dateutil.relativedelta import relativedelta
import requests
from playwright.sync_api import sync_playwright, Playwright
from playwright.async_api import async_playwright
from apscheduler.executors.pool import ThreadPoolExecutor
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import traceback
import platform
from telegram.ext import CallbackQueryHandler
import asyncio
import time
import traceback
from datetime import datetime
import os
import sys

# Fix for Windows Playwright issue (if using Playwright)
if sys.platform.startswith('win'):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    
# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Configuration
DOWNLOAD_DIR = os.getcwd()
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

# Browser configuration for server environment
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

IS_SERVER = platform.system() == "Linux"

if IS_SERVER:
    # Set virtual display for Playwright headless=False
    os.environ['DISPLAY'] = ':99'
    os.makedirs("logs", exist_ok=True)
    os.makedirs("downloads", exist_ok=True)
    print("✅ Server environment configured")
    print(f"✅ Display set to: {os.environ.get('DISPLAY')}")
    print(f"✅ Current directory: {os.getcwd()}")

    # Add file handler for server logging
    file_handler = logging.FileHandler('logs/bot_server.log')
    file_handler.setLevel(logging.INFO)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    logging.getLogger().addHandler(file_handler)
    print("✅ Server logging configured")
else:
    print("🖥️ Running on local machine")

# ----------------------------------------------------------------- Configuration -------------------------------------------------------------------------------------------------------------
# Configure executors
executors = {
    'default': ThreadPoolExecutor(1)
}

# Create scheduler
scheduler = AsyncIOScheduler(executors=executors)

group_chats_allowed = [
    "bot test nocas",
    "EOM [GF]",
    "Valerius nocas",
    "TV [GF]",
    "AFF P/L [GF]",
    "DEPREC [GF]", 
    "SS Campaigns",
    "CRSCR [GF]",
    "eCPA T-1 [GF]"
]

ORIGINAL_FILES = [
    'a1_master_database_gf.xlsx',
    'bot_serv-GF.py',
    'bot_serv-KT_GF_base.py',
    'convert_notebook.py',
    'GF_EOM-Rubric.xlsx',
    'GF_EOM-Rubric_Revisions.xlsx',
    'GF_Project_1.ipynb',
    'GF_Project_2.ipynb',
    'GF_Project_3.ipynb',
    'GF_Project_4.ipynb',
    'GF_Project_5.ipynb',
    'GF_Project_6.ipynb',
    'Goldie call.txt',
    'GWID_local_GF.xlsx',
    'KT_Project_6_serv.ipynb',
    'Master_Reconciliation_GF.xlsx',
    'NEF_Project_5_serv.ipynb',
    'README.md',
    'requirements.txt',
    'server_operations_guide.txt',
    'test_download_files.py',
    'test_project6_playwright_only.py',
    'test_project6_playwright.py',
    'test_project6_simple.py',
    'tv_database_gf.xlsx',
    'logs',
    'tmp',
]

# ============== PARALLEL EXECUTION SYSTEM (KT PATTERN) ==============

# LAYER 5: Main Project Functions with Retry Logic
def main_function_Project_5_GF():
    """Main function for Project 5 (TV) - Actual project logic with retry mechanism"""
    max_retries = 3
    retry_delay = 10  # seconds

    for attempt in range(1, max_retries + 1):
        try:
            print(f"🟢 [Project 5] Attempt {attempt}: Starting execution")

            # Run Project 5 every 30 minutes (no hourly restriction)
            print(f"🚀 [Project 5] Running TV automation every 30 minutes")

            # Run the actual Project 5 tasks
            with sync_playwright() as playwright:
                Playwright_GF_Project_5(playwright)
                success, output_path, message = run_gf_project_5_notebook()

                if success and message:
                    formatted_message = output_format_gf5(message)
                    print(f"🚨 [Project 5] output_message:\n{formatted_message}")
                    send_TV_message_Project_5("-4873260773", formatted_message, "7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE")
                    print("✅ [Project 5] Completed successfully")
                    break
                else:
                    raise Exception("Failed to get output_message from Project 5 notebook")

        except Exception as e:
            print(f"❌ [Project 5] Error in attempt {attempt}: {str(e)}")
            traceback.print_exc()
            if attempt < max_retries:
                print(f"🔄 [Project 5] Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                print("❌ [Project 5] All retry attempts failed")
                raise

def main_function_Project_6_GF():
    """Main function for Project 6 (AFF P/L) - Actual project logic with retry mechanism"""
    max_retries = 3
    retry_delay = 10  # seconds

    for attempt in range(1, max_retries + 1):
        try:
            print(f"🟢 [Project 6] Attempt {attempt}: Starting execution")

            # Run the actual Project 6 tasks
            with sync_playwright() as playwright:
                Playwright_GF_Project_6(playwright)
                success, output_path, message = run_gf_project_6_notebook()

                if success and message:
                    formatted_message = output_format_gf6(message)
                    print(f"🚨 [Project 6] output_message:\n{formatted_message}")
                    send_TV_message_Project_5("-4933759782", formatted_message, "7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE")
                    print("✅ [Project 6] Completed successfully")
                    break
                else:
                    raise Exception("Failed to get output_message from Project 6 notebook")

        except Exception as e:
            print(f"❌ [Project 6] Error in attempt {attempt}: {str(e)}")
            traceback.print_exc()
            if attempt < max_retries:
                print(f"🔄 [Project 6] Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                print("❌ [Project 6] All retry attempts failed")
                raise

# Project 8 already has main_function_Project_8_GF defined at line 2172

# LAYER 4: Async Wrappers for Each Project
async def run_project_5_async_GF():
    """Async wrapper for Project 5"""
    def run_project_5_sync():
        print("🚀 [Project 5] Starting execution...")
        try:
            main_function_Project_5_GF()
            print("✅ [Project 5] Completed execution")
        except Exception as e:
            print(f"❌ [Project 5] Failed: {e}")
            raise

    # Run in thread to avoid blocking
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, run_project_5_sync)

async def run_project_6_async_GF():
    """Async wrapper for Project 6"""
    def run_project_6_sync():
        print("🚀 [Project 6] Starting execution...")
        try:
            main_function_Project_6_GF()
            print("✅ [Project 6] Completed execution")
        except Exception as e:
            print(f"❌ [Project 6] Failed: {e}")
            raise

    # Run in thread to avoid blocking
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, run_project_6_sync)

async def run_project_8_async_GF():
    """Async wrapper for Project 8"""
    def run_project_8_sync():
        print("🚀 [Project 8] Starting execution...")
        try:
            # Check timing conditions for Project 8
            if should_run_project_8():
                main_function_Project_8_GF()
                print("✅ [Project 8] Completed execution")
            else:
                print("⏭️ [Project 8] Skipped due to timing conditions")
        except Exception as e:
            print(f"❌ [Project 8] Failed: {e}")
            raise

    # Run in thread to avoid blocking
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, run_project_8_sync)

# LAYER 3: Parallel Orchestrator
async def run_projects_parallel_GF():
    """Run Projects 5, 6, and 8 in parallel"""
    print(f"🚀 Starting 3-way parallel execution at {datetime.now().strftime('%H:%M:%S')}")

    try:
        # Run all three projects concurrently using asyncio.gather
        # return_exceptions=True ensures one failure doesn't stop others
        results = await asyncio.gather(
            run_project_5_async_GF(),
            run_project_6_async_GF(),
            run_project_8_async_GF(),
            return_exceptions=True  # CRITICAL: Don't fail if one project fails
        )

        # Check results and report status
        project_names = ["Project 5", "Project 6", "Project 8"]
        for i, result in enumerate(results):
            project_name = project_names[i]
            if isinstance(result, Exception):
                print(f"❌ [{project_name}] Failed with error: {result}")
            else:
                print(f"✅ [{project_name}] Completed successfully")

        # Final cleanup after all projects
        print("🧹 Performing final cleanup...")
        current_dir = os.getcwd()
        delete_unwanted_files(current_dir, ORIGINAL_FILES)

    except Exception as e:
        print(f"❌ Parallel execution failed: {e}")
        traceback.print_exc()

    print(f"🏁 3-way parallel execution completed at {datetime.now().strftime('%H:%M:%S')}")

# LAYER 2: Scheduler Wrapper
def schedule_parallel_execution_GF():
    """Wrapper for asyncio parallel execution - for use with schedulers"""
    try:
        asyncio.run(run_projects_parallel_GF())
    except Exception as e:
        print(f"❌ Scheduler error (parallel): {e}")
        traceback.print_exc()

# TESTING AND VALIDATION FUNCTIONS
async def test_parallel_execution():
    """Test function to run parallel execution manually"""
    print("🧪 Testing parallel execution...")
    await run_projects_parallel_GF()

def manual_parallel_trigger():
    """Manual trigger for parallel execution (for testing)"""
    print("🔧 Manual parallel trigger activated")
    asyncio.run(test_parallel_execution())

# LAYER 1: Scheduler Setup
def setup_parallel_scheduler_GF():
    """Setup scheduler to run projects in parallel"""

    # Clear any existing jobs
    scheduler.remove_all_jobs()

    # Add the parallel execution job
    scheduler.add_job(
        schedule_parallel_execution_GF,
        'cron',
        hour='14-23,0-4',
        minute='*/30',  # Run every 30 minutes
        misfire_grace_time=120,
        timezone=pytz.timezone('Europe/Lisbon'),
        id='parallel_projects_job_GF',
        max_instances=1,  # Prevent overlapping executions
        coalesce=True     # Skip missed jobs
    )

    print("📅 Parallel scheduler configured for Projects 5, 6 & 8")
    print("⏰ Schedule: Every 30 minutes from 14:00-04:00")

    # Add the monthly EOM job
    scheduler.add_job(
        run_call_Project_3_GF_monthly_sync,
        'cron',
        day=1,
        hour=15,
        minute=0,
        timezone=pytz.timezone('Europe/Lisbon'),
        misfire_grace_time=120,
        id='monthly_eom_job_GF'
    )
    print("📅 Monthly EOM scheduler configured for first day of month at 15:00")

    # Add the daily 9am trigger
    scheduler.add_job(
        daily_9am_trigger,
        'cron',
        hour=9,
        minute=0,
        timezone=pytz.timezone('Europe/Lisbon'),
        misfire_grace_time=60,
        id='daily_9am_job_GF'
    )
    print("📅 Daily 9am trigger configured")

    # Add Project 3 scheduler to run on 1st of each month at 1am
    scheduler.add_job(
        run_call_Project_3_GF_monthly_sync,
        'cron',
        day="1",
        hour=1,
        minute=0,
        timezone=pytz.timezone('US/Eastern'),
        misfire_grace_time=120,
        id='project_3_monthly_job_GF'
    )
    print("📅 Project 3 scheduler added to run on 1st of each month at 1am (NY time)")

    # Add Project 8 midnight scheduler
    scheduler.add_job(
        main_function_Project_8_GF,
        'cron',
        hour=23,
        minute=58,
        timezone=pytz.timezone('US/Eastern'),
        misfire_grace_time=120,
        id='project_8_midnight_job_GF'
    )
    print("📅 Project 8 midnight scheduler added for 23:58 (NY time)")

    try:
        scheduler.start()
        print("✅ Scheduler started successfully")
        return scheduler
    except Exception as e:
        print(f"❌ Failed to start scheduler: {e}")
        return None

# ----------------------------------------------------------------- General Functions -------------------------------------------------------------------------------------------------------------
def delete_unwanted_files(current_dir, files_to_keep):
    """
    Deletes all files in the specified directory except those listed in files_to_keep.
    
    Args:
        current_dir (str): The directory path where files will be deleted
        files_to_keep (list): List of filenames to preserve
    """
    # Get a list of all files in the current directory
    try:
        all_files = os.listdir(current_dir)
    except Exception as e:
        print(f"⚠️ Error accessing directory {current_dir}: {e}")
        return
    
    # Count tracking variables
    deleted_count = 0
    error_count = 0
    
    # Loop through all files and delete them if they are not in the files_to_keep list
    for filename in all_files:
        file_path = os.path.join(current_dir, filename)
        
        # Skip directories
        if os.path.isdir(file_path):
            continue
            
        # Delete file if not in the keep list
        if filename not in files_to_keep:
            try:
                os.remove(file_path)
                print(f"🧽 Deleted file: {filename}")
                deleted_count += 1
            except Exception as e:
                print(f"⚠️ Failed to delete file: {filename} - {e}")
                error_count += 1
    
    # Print summary
    print(f"\n✅ Cleanup complete: {deleted_count} files deleted, {error_count} errors occurred")
    print(f"🔒 Preserved files: {', '.join(files_to_keep)}")

# ----------------------------------------------------------------- GOLDFINGER PROJECT 1 (DEPREC) -------------------------------------------------------------------------------------------------------------

def clean_p1_message_gf(message: str) -> str:
    if message is None:
        return "No message to display"
        
    keywords = ["Report", "Repeat", "New", "From", "Deposited", "deposited"]
    lines = message.strip().split('\n')
    cleaned_lines = []

    for line in lines:
        if any(keyword in line for keyword in keywords):
            cleaned_lines.append(f"<b>{line}</b>")
        else:
            cleaned_lines.append(line)

    return '\n'.join(cleaned_lines)

def run_gf_project_1_notebook():
    notebook_path = "GF_Project_1.ipynb"
    output_path = "GF_Project_1_serv_output.ipynb"

    # Add file existence check
    if not os.path.exists(notebook_path):
        error_msg = f"Notebook file {notebook_path} not found"
        print(f"❌ {error_msg}")
        return False, error_msg, None

    try:
        pm.execute_notebook(
            notebook_path,
            output_path,
            kernel_name="python3",
            cwd=os.getcwd()
        )
        print("✅ GF Project 1 notebook executed successfully.")

        # Extract the clean_message from the code cell that prints it
        message = None
        try:
            with open(output_path, 'r', encoding='utf-8') as f:
                nb = nbformat.read(f, as_version=4)

            for cell in nb['cells']:
                if cell['cell_type'] == 'code':
                    source = cell.get('source', '')
                    if 'print(clean_message)' in source or 'print("--- Filtered Message ---")' in source:
                        for output in cell.get('outputs', []):
                            if 'text' in output:
                                message = output['text'].strip()
                                break
                            elif 'data' in output and 'text/plain' in output['data']:
                                message = output['data']['text/plain'].strip()
                                break
                if message:
                    break

            if message:
                print(f"✅ Message extracted:\n{message}")
            else:
                print("⚠️ Warning: No clean_message found in any print cell.")
                message = "No message was generated from the notebook execution."

        except Exception as e:
            print(f"❌ Error extracting message from notebook: {str(e)}")
            message = f"Error extracting message: {str(e)}"

        return True, output_path, message

    except Exception as e:
        import traceback
        traceback_str = traceback.format_exc()
        print(f"❌ GF Project 1 notebook failed:\n{traceback_str}")
        return False, traceback_str, None

async def handle_Project_1_GF(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.message.chat_id
    file_name = update.message.document.file_name if update.message.document else None

    print(f"✅ Project 1 handler received file: {file_name}")

    try:
        # Create tmp directory if it doesn't exist
        os.makedirs("tmp", exist_ok=True)
        current_dir = os.getcwd()
        
        # Download the file
        file = await context.bot.get_file(update.message.document.file_id)
        file_path = os.path.join(current_dir, file_name)
        await file.download_to_drive(file_path)
        print(f"📥 File saved: {file_path}")

        # Extract if it's a ZIP file
        if file_name.lower().endswith('.zip'):
            with zipfile.ZipFile(file_path, 'r') as zip_ref:
                zip_ref.extractall(current_dir)
            print(f"📦 ZIP extracted: {file_path}")

    except Exception as e:
        await update.message.reply_text(f"❌ Error processing file: {str(e)}")
        print(f"❌ Error processing file: {str(e)}")
        return

    # Track received files in chat_data
    if 'gf_files' not in context.chat_data:
        context.chat_data['gf_files'] = []

    context.chat_data['gf_files'].append(file_path)
    print(f"📁 Current GF files received: {context.chat_data['gf_files']}")

    # Check if both required files are present
    has_csv_xl = any((('deprec' in f.lower() or 'export' in f.lower()) and (f.endswith('.csv') or f.endswith('.xlsx') or f.endswith('.xls'))) for f in context.chat_data['gf_files'])
    has_zip = any(('gf' in f.lower() and 'zip' in f.lower()) for f in context.chat_data['gf_files'])

    print(f"📊 File status - CSV/XL: {has_csv_xl}, ZIP: {has_zip}")

    if not (has_csv_xl and has_zip):
        print("⏳ Waiting for both Reconciliation CSV and GF ZIP...")
        return

    # Send a processing message
    processing_message = await context.bot.send_message(
        chat_id=chat_id,
        text="⏳ Analyzing your files, please wait...",
        parse_mode="HTML"
    )

    print("✅ Both GF files received — running notebook.")
    context.chat_data["gf_files"] = []  # Clear buffer after using

    # Execute notebook
    success, result, message = run_gf_project_1_notebook()

    # Clean the message
    message = clean_p1_message_gf(message)

    if success:
        matching_files = glob.glob("GF_Reconciliation_tool_output*")
        if matching_files:
            file_to_send = matching_files[0]
            with open(file_to_send, "rb") as doc:
                await context.bot.send_document(
                    chat_id=chat_id,
                    document=doc,
                    filename=os.path.basename(file_to_send),
                    caption="📊 Files analyzed, here´s the output for GF Reconciliation tool."
                )
            
            # Send the message report if it exists
            if message:
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=message,
                    parse_mode="HTML"
                )
        else:
            await update.message.reply_text("✅ Notebook ran, but no output file was found.")
    else:
        await update.message.reply_text("❌ GF Project 1 notebook failed silently — please check with the developer.")
        print(f"❌ Notebook error:\n{result}")
    
    # Delete unwanted files
    current_dir = os.getcwd()
    delete_unwanted_files(current_dir, ORIGINAL_FILES)

# ----------------------------------------------------------------- GOLDFINGER PROJECT 3 (EOM) -------------------------------------------------------------------------------------------------------------
async def Playwright_Vrio_GF_Project_3_async(playwright):
    from datetime import datetime
    import os
    import time

    max_retries = 3
    retry_delay = 5  # seconds

    filename = f"EOM_Fcast_{datetime.now().strftime('%Y-%m-%d')}.csv"
    final_path = os.path.join(DOWNLOAD_DIR, filename)

    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"🟢 Attempt {attempt}: Starting EOM Playwright automation...")

            browser = await playwright.chromium.launch(
                headless=False,
                args=BROWSER_ARGS
            )
            context = await browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                accept_downloads=True
            )
            page = await context.new_page()

            # Go to login page
            logger.info("Navigating to login page...")
            await page.goto("https://goldie.vrio.app/auth/login", timeout=30000)

            # Login with retries
            login_success = False
            for login_attempt in range(3):
                try:
                    logger.info(f"Login attempt {login_attempt + 1}...")
                    await page.get_by_placeholder("email").click(timeout=10000)
                    await page.get_by_placeholder("email").fill("team123@team123proton.com")
                    await page.get_by_placeholder("password").click(timeout=10000)
                    await page.get_by_placeholder("password").fill("j8R@C#@!@35QE7^Tn8")
                    await page.get_by_role("button", name="Login").click(timeout=10000)
                    await page.wait_for_load_state("networkidle", timeout=20000)
                    login_success = True
                    break
                except Exception as e:
                    logger.error(f"Login attempt {login_attempt + 1} failed: {e}")
                    if login_attempt < 2:
                        await page.reload()
                        time.sleep(2)
            if not login_success:
                raise Exception("Failed to login after multiple attempts")

            # Navigate to Analytics
            logger.info("Navigating to Analytics...")
            analytics_link = page.get_by_role("link", name=" Analytics")
            await analytics_link.wait_for(state="visible", timeout=10000)
            await analytics_link.click()
            await page.wait_for_load_state("networkidle", timeout=20000)

            # Go to Saved Reports tab
            logger.info("Opening Saved Reports...")
            saved_reports_tab = page.get_by_role("tab", name="Saved Reports")
            await saved_reports_tab.wait_for(state="visible", timeout=10000)
            await saved_reports_tab.click()
            await page.wait_for_load_state("networkidle", timeout=20000)

            # Open EOM-View
            logger.info("Opening EOM-View...")
            eom_view_link = page.get_by_role("link", name="EOM Fee Fcast")
            await eom_view_link.wait_for(state="visible", timeout=10000)
            await eom_view_link.click()
            await page.wait_for_load_state("networkidle", timeout=20000)

            # Export the report
            logger.info("Initiating download...")
            more_options = page.get_by_role("button", name="More Options ")
            await more_options.wait_for(state="visible", timeout=10000)
            await more_options.click()
            await page.wait_for_timeout(2000)

            async with page.expect_download(timeout=30000) as download_info:
                logger.info("Pressed Export Report")
                export_link = page.get_by_role("link", name="Export Report")
                await export_link.wait_for(state="visible", timeout=10000)
                await export_link.click()

            download = await download_info.value
            await download.save_as(final_path)
            logger.info(f"✅ File downloaded and saved as: {final_path}")

            await context.close()
            await browser.close()
            return  # Success, exit the retry loop

        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {str(e)}")
            if attempt < max_retries:
                logger.info(f"Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                logger.error("All retry attempts failed")
                raise

async def Playwright_Vrio_GF_Project_3_async_monthly(playwright):
    """
    Playwright function for fetching monthly EOM report from MEOM
    Key difference: Uses MEOM instead of EOM Fee Fcast for monthly reports
    """
    from datetime import datetime
    import os
    import time

    max_retries = 3
    retry_delay = 5  # seconds

    filename = f"EOM_Fcast_{datetime.now().strftime('%Y-%m-%d')}.csv"
    final_path = os.path.join(DOWNLOAD_DIR, filename)

    for attempt in range(1, max_retries + 1):
        browser = None
        context_browser = None
        try:
            print(f"🟢 Attempt {attempt}: Starting monthly EOM Playwright automation...")

            browser = await playwright.chromium.launch(
                headless=False,
                args=BROWSER_ARGS
            )
            context_browser = await browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                accept_downloads=True
            )
            page = await context_browser.new_page()

            # Login process (same as manual version)
            print("Navigating to login page...")
            await page.goto("https://goldie.vrio.app/auth/login", timeout=30000)

            # Login with retries
            login_success = False
            for login_attempt in range(3):
                try:
                    print(f"Login attempt {login_attempt + 1}...")
                    await page.get_by_placeholder("email").click(timeout=10000)
                    await page.get_by_placeholder("email").fill("team123@team123proton.com")
                    await page.get_by_placeholder("password").click(timeout=10000)
                    await page.get_by_placeholder("password").fill("j8R@C#@!@35QE7^Tn8")
                    await page.get_by_role("button", name="Login").click(timeout=10000)
                    await page.wait_for_load_state("networkidle", timeout=20000)
                    login_success = True
                    break
                except Exception as e:
                    print(f"Login attempt {login_attempt + 1} failed: {e}")
                    if login_attempt < 2:
                        await page.reload()
                        time.sleep(2)
            if not login_success:
                raise Exception("Failed to login after multiple attempts")

            # Navigate to Analytics
            print("Navigating to Analytics...")
            analytics_link = page.get_by_role("link", name=" Analytics")
            await analytics_link.wait_for(state="visible", timeout=10000)
            await analytics_link.click()
            await page.wait_for_load_state("networkidle", timeout=20000)

            # Go to Saved Reports tab
            print("Opening Saved Reports...")
            saved_reports_tab = page.get_by_role("tab", name="Saved Reports")
            await saved_reports_tab.wait_for(state="visible", timeout=10000)
            await saved_reports_tab.click()
            await page.wait_for_load_state("networkidle", timeout=20000)

            # CRITICAL: Open MEOM (Monthly version)
            print("Opening MEOM...")
            eom_view_link = page.get_by_role("link", name="MEOM")
            await eom_view_link.wait_for(state="visible", timeout=10000)
            await eom_view_link.click()
            await page.wait_for_load_state("networkidle", timeout=20000)

            # Export the report
            print("Initiating download...")
            more_options = page.get_by_role("button", name="More Options ")
            await more_options.wait_for(state="visible", timeout=10000)
            await more_options.click()
            await page.wait_for_timeout(2000)

            async with page.expect_download(timeout=30000) as download_info:
                print("Pressed Export Report")
                export_link = page.get_by_role("link", name="Export Report")
                await export_link.wait_for(state="visible", timeout=10000)
                await export_link.click()

            download = await download_info.value
            await download.save_as(final_path)
            print(f"✅ File downloaded and saved as: {final_path}")

            await context_browser.close()
            await browser.close()
            return  # Success, exit the retry loop

        except Exception as e:
            print(f"Attempt {attempt} failed: {str(e)}")
            if context_browser:
                try:
                    await context_browser.close()
                except:
                    pass
            if browser:
                try:
                    await browser.close()
                except:
                    pass
            if attempt < max_retries:
                print(f"Retrying in {retry_delay} seconds...")
                await asyncio.sleep(retry_delay)
            else:
                print("All retry attempts failed")
                raise

def send_message_monthly_eom(text, chat_id=-4858225046):
    """Send a message to a specific chat using environment variable for token"""
    token = "7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE"
    if not token:
        print("❌ Error: TELEGRAM_BOT_TOKEN environment variable not set")
        return False

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML"
    }
    response = requests.post(url, data=data)
    print(f"📨 Message sent to chat {chat_id}: {response.status_code}")
    return response.status_code == 200

def run_gf_project_notebook3():
    notebook_path = "GF_Project_3.ipynb"
    output_path = "GF_Project_3_output.ipynb"

    if not os.path.exists(notebook_path):
        error_msg = f"Notebook file {notebook_path} not found"
        print(f"❌ {error_msg}")
        return False, error_msg, None, None

    try:
        pm.execute_notebook(
            notebook_path,
            output_path,
            kernel_name="python3",
            cwd=os.getcwd()
        )
        print("✅ GF Project 3 notebook executed successfully.")

        # Extract the main message
        message = None
        with open(output_path, 'r', encoding='utf-8') as f:
            nb = nbformat.read(f, as_version=4)

        for cell in nb['cells']:
            if cell['cell_type'] == 'code' and 'print(message_p3)' in cell.get('source', ''):
                for output in cell.get('outputs', []):
                    if 'text' in output:
                        message = output['text'].strip()
                        break
                    elif 'data' in output and 'text/plain' in output['data']:
                        message = output['data']['text/plain'].strip()
                        break
            if message:
                break

        # NEW: Extract missing processor alerts
        missing_processor_list = None
        for cell in nb['cells']:
            if cell['cell_type'] == 'code' and 'print(missing_processor_alert)' in cell.get('source', ''):
                for output in cell.get('outputs', []):
                    if 'text' in output:
                        missing_processor_list = output['text'].strip()
                        break
                    elif 'data' in output and 'text/plain' in output['data']:
                        missing_processor_list = output['data']['text/plain'].strip()
                        break
            if missing_processor_list:
                break

        if message:
            print(f"✅ Message extracted:\n{message}")
        else:
            print("⚠️ Warning: No message found in any print(message) cell.")

        # ENHANCED: Return 4 values instead of 3
        return True, output_path, message, missing_processor_list

    except Exception as e:
        import traceback
        traceback_str = traceback.format_exc()
        print(f"❌ GF notebook failed:\n{traceback_str}")
        return False, traceback_str, None, None  # Consistent 4-value return

def output_format_gf3(text):
    for line in text.split('\n'):
        if "EOM" in line or "Total" in line:
            text = text.replace(line, f"<b>{line}</b>")
    return text

def output_format_gf3_revisions(text):
    """Format missing processor alerts - make the entire message bold"""
    if not text:
        return text
    return f"<b>{text}</b>"

async def handle_Project_3_GF(update, context):
    chat_id = update.message.chat_id
    group_chat_name = update.message.chat.title if update.message.chat else None
    tmessage = update.message.caption if update.message.caption else update.message.text if update.message.text else ""
    if group_chat_name not in group_chats_allowed:
        print("❌ Bot not allowed in this chat")
        return
    try:
        file = await context.bot.get_file(update.message.document.file_id)
        file_name = update.message.document.file_name
        current_dir = os.getcwd()
        file_path = os.path.join(current_dir, file_name)
        print(f"📂 Current directory: {current_dir}")
        print(f"📄 Attempting to save file to: {file_path}")
        if not os.access(current_dir, os.W_OK):
            print(f"⚠️ Warning: Directory {current_dir} is not writable")
            await context.bot.send_message(
                chat_id=chat_id,
                text="⚠️ Bot doesn't have permission to save files in its directory."
            )
            return
        await file.download_to_drive(file_path)
        if not os.path.exists(file_path):
            print(f"❌ File not found after download attempt: {file_path}")
            await context.bot.send_message(
                chat_id=chat_id,
                text="❌ Failed to save the file. Please try again."
            )
            return
        print(f"✅ File successfully saved: {file_path}")
        result, output_path, message, missing_processor_list = run_gf_project_notebook3()
        message = output_format_gf3(message)
        if result:
            if message:
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=message,
                    parse_mode="HTML"
                )

            # ENHANCED: Send missing processor alerts if any
            if missing_processor_list:
                formatted_missing_processors = output_format_gf3_revisions(missing_processor_list)
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=formatted_missing_processors,
                    parse_mode="HTML"
                )
            else:
                await context.bot.send_message(
                    chat_id=chat_id,
                    text="✅ Notebook executed successfully, but no message found."
                )
            if "include" in tmessage or "file" in tmessage or "excel" in tmessage:
                excel_file_path = "EOM_Report.xlsx"
                if os.path.exists(excel_file_path):
                    with open(excel_file_path, "rb") as excel_file:
                        await context.bot.send_document(
                            chat_id=chat_id,
                            document=excel_file,
                            filename=os.path.basename(excel_file_path),
                            caption="📊 Here is the requested Excel file."
                        )
                else:
                    await context.bot.send_message(
                        chat_id=chat_id,
                        text="⚠️ Excel file not found."
                    )
        else:
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"❌ Failed to execute the notebook: {output_path}"
            )
        current_dir = os.getcwd()
        delete_unwanted_files(current_dir, ORIGINAL_FILES)
    except Exception as e:
        await context.bot.send_message(
            chat_id=chat_id,
            text=f"❌ An error occurred while processing the file: {e}"
        )

async def call_Project_3_GF(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("🔍 Calling Project 3 GF")
    print(update)
    chat_id = update.message.chat_id
    group_chat_name = update.message.chat.title if update.message.chat else None

    if group_chat_name not in group_chats_allowed:
        print("❌ Bot not allowed in this chat")
        return

    # Send initial processing message
    processing_msg = await context.bot.send_message(
        chat_id=chat_id,
        text="⏳ Fetching the EOM View report, please wait..."
    )
    try:
        async with async_playwright() as playwright:
            await Playwright_Vrio_GF_Project_3_async(playwright)
        await processing_msg.edit_text("✅ EOM View report fetched successfully.")

        # Run the notebook
        success, result, message, missing_processor_list = run_gf_project_notebook3()

        # Get the message in bold as wanted
        message = output_format_gf3(message)

        if success:
            if message:
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=message,
                    parse_mode="HTML"
                )

            # ENHANCED: Send missing processor alerts if any
            if missing_processor_list:
                formatted_missing_processors = output_format_gf3_revisions(missing_processor_list)
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=formatted_missing_processors,
                    parse_mode="HTML"
                )
            else:
                await context.bot.send_message(
                    chat_id=chat_id,
                    text="✅ Notebook executed successfully, but no message found."
                )
        else:
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"❌ Failed to execute the notebook: {result}"
            )

        # Clean up files
        current_dir = os.getcwd()
        delete_unwanted_files(current_dir, ORIGINAL_FILES)

    except Exception as e:
        await context.bot.send_message(
            chat_id=chat_id,
            text=f"❌ An error occurred: {e}"
        )



async def call_Project_4_GF_daily():
    """Async function to handle Project 4 daily stats"""
    try:
        print("🕘 Starting Project 4 daily stats...")
        
        # Use async playwright
        async with async_playwright() as playwright:
            await Playwright_GF_Project_4_async(playwright)  # ✅ Now with await
        
        # Run notebook
        success, result, message = run_gf_project_4_notebook()
        
        if success and message:
            formatted_message = output_format_gf8(message)
            # Use appropriate sending function and chat ID
            send_TV_message_Project_5(-4928475299, formatted_message, "7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE")
            print("✅ Project 4 daily stats sent successfully")
        else:
            print("❌ Failed to process Project 4 notebook")
            
        # Add cleanup
        current_dir = os.getcwd()
        delete_unwanted_files(current_dir, ORIGINAL_FILES)
            
    except Exception as e:
        print(f"❌ Error in Project 4 daily: {e}")
        import traceback
        traceback.print_exc()


async def call_Project_3_GF_monthly():
    print("🔍 Calling Project 3 GF monthly")
    chat_id = -4858225046 # EOM chat ID

    # Send formatted header with previous month
    last_month_date = datetime.now() - relativedelta(months=1)
    last_month = last_month_date.strftime('%B %Y')  # e.g., "August 2025"
    last_m_message = f"<b>EOM report for {last_month}:</b>"
    send_message_monthly_eom(last_m_message, chat_id)

    # Send initial processing message
    send_message_monthly_eom("⏳ Goldfinger Companion is fetching the monthly EOM View report, please wait...", chat_id)

    try:
        # Step 1: Fetch MEOM report using monthly function
        async with async_playwright() as playwright:
            await Playwright_Vrio_GF_Project_3_async_monthly(playwright)

        send_message_monthly_eom("✅ Monthly EOM View report fetched successfully.", chat_id)

        # Step 2: Run the notebook with enhanced return values
        success, result, message, missing_processor_list = run_gf_project_notebook3()

        # Step 3: Format messages
        if message:
            message = output_format_gf3(message)
        if missing_processor_list:
            missing_processor_list = output_format_gf3_revisions(missing_processor_list)

        # Step 4: Send results
        if success:
            if message:
                send_message_monthly_eom(message, chat_id)
            else:
                send_message_monthly_eom("🟢 Notebook executed successfully, but no message found.", chat_id)

            # CRITICAL: Send missing processor alerts
            if missing_processor_list:
                send_message_monthly_eom(missing_processor_list, chat_id)
        else:
            send_message_monthly_eom(f"❌ Failed to execute the notebook: {result}", chat_id)

        # Step 5: Clean up files
        current_dir = os.getcwd()
        delete_unwanted_files(current_dir, ORIGINAL_FILES)

    except Exception as e:
        print(f"❌ Error running Playwright_Vrio_GF_Project_3: {e}")
        send_message_monthly_eom(f"❌ Error running monthly EOM automation: {e}", chat_id)

# CRITICAL: Add Project 3 monthly scheduler function definition
def run_call_Project_3_GF_monthly_sync():
    """Sync wrapper for async monthly EOM function"""
    import asyncio
    try:
        asyncio.run(call_Project_3_GF_monthly())
    except Exception as e:
        print(f"❌ Error in monthly GF EOM job: {e}")
        import traceback
        traceback.print_exc()

def daily_9am_trigger():
    """Daily 9am Lisbon time trigger function"""
    import asyncio
    try:
        print("🕘 9am Lisbon trigger activated")
        asyncio.run(call_Project_4_GF_daily())
        # Add your custom logic here
        # Example: You can call any existing function or create new automation

    except Exception as e:
        print(f"❌ Error in daily 9am job: {e}")
        import traceback
        traceback.print_exc()

# ----------------------------------------------------------------- GOLDFINGER PROJECT 5 (TV) -------------------------------------------------------------------------------------------------------------


async def Playwright_GF_Project_4_async(playwright):
    from datetime import datetime
    import os
    import time
    import asyncio

    max_retries = 3
    retry_delay = 5  # seconds

    filename = f"Traffic_View_eCPA_EXPORT_{datetime.now().strftime('%Y-%m-%d')}.csv"
    final_path = os.path.join(DOWNLOAD_DIR, filename)

    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"🟢 Attempt {attempt}: Starting TV Playwright automation...")

            browser = await playwright.chromium.launch(
                headless=False,
                args=BROWSER_ARGS
            )
            context = await browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                accept_downloads=True,
                ignore_https_errors=True
            )
            page = await context.new_page()
            # Make navigation more tolerant on slower/bursty networks
            page.set_default_timeout(120000)
            page.set_default_navigation_timeout(120000)

            # Go to login page
            logger.info("Navigating to login page...")
            await page.goto("https://goldie.vrio.app/auth/login", wait_until="networkidle")

            # Login with retries
            login_success = False
            for login_attempt in range(3):
                try:
                    logger.info(f"Login attempt {login_attempt + 1}...")
                    await page.get_by_placeholder("email").click()
                    await page.get_by_placeholder("email").fill("team123@team123proton.com")
                    await page.get_by_placeholder("password").click()
                    await page.get_by_placeholder("password").fill("j8R@C#@!@35QE7^Tn8")
                    await page.get_by_role("button", name="Login").click()
                    await page.wait_for_load_state("networkidle")
                    login_success = True
                    break
                except Exception as e:
                    logger.error(f"Login attempt {login_attempt + 1} failed: {e}")
                    if login_attempt < 2:
                        await page.reload()
                        await asyncio.sleep(2)
            if not login_success:
                raise Exception("Failed to login after multiple attempts")

            # Navigate to Analytics
            logger.info("Navigating to Analytics...")
            analytics_link = page.get_by_role("link", name=" Analytics")
            await analytics_link.wait_for(state="visible", timeout=10000)
            await analytics_link.click()
            await page.wait_for_load_state("networkidle")

            # Go to Saved Reports tab
            logger.info("Opening Saved Reports...")
            saved_reports_tab = page.get_by_role("tab", name="Saved Reports")
            await saved_reports_tab.wait_for(state="visible", timeout=10000)
            await saved_reports_tab.click()
            await page.wait_for_load_state("networkidle")

            # Open Traffic View (changed from Traffic View 1)
            logger.info("Opening Traffic View...")
            await page.get_by_role("link", name=" Traffic View eCPA").click()
            await page.wait_for_load_state("networkidle")
            await asyncio.sleep(3)  # Wait for report to load


            # Export the report
            logger.info("Initiating download...")
            more_options = page.get_by_role("button", name="More Options ")
            await more_options.wait_for(state="visible", timeout=10000)
            await more_options.click()
            await page.wait_for_timeout(2000)
            async with page.expect_download(timeout=30000) as download_info:
                logger.info("Pressed Export Report")
                export_link = page.get_by_role("link", name="Export Report")
                await export_link.wait_for(state="visible", timeout=10000)
                await export_link.click()
            download = await download_info.value
            await download.save_as(final_path)
            logger.info(f"✅ File downloaded and saved as: {final_path}")
            await context.close()
            await browser.close()
            return  # Success, exit the retry loop
        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {str(e)}")
            if attempt < max_retries:
                logger.info(f"Retrying in {retry_delay} seconds...")
                await asyncio.sleep(retry_delay)
            else:
                logger.error("All retry attempts failed")
                raise

def Playwright_GF_Project_5(playwright):
    from datetime import datetime
    import os
    import time

    max_retries = 3
    retry_delay = 5  # seconds

    filename = f"Project5_{datetime.now().strftime('%Y-%m-%d')}.csv"
    final_path = os.path.join(DOWNLOAD_DIR, filename)

    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"🟢 Attempt {attempt}: Starting TV Playwright automation...")

            browser = playwright.chromium.launch(
                headless=False,
                args=BROWSER_ARGS
            )
            context = browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                accept_downloads=True,
                ignore_https_errors=True
            )
            page = context.new_page()
            # Make navigation more tolerant on slower/bursty networks
            page.set_default_timeout(120000)
            page.set_default_navigation_timeout(120000)

            # Go to login page
            logger.info("Navigating to login page...")
            page.goto("https://goldie.vrio.app/auth/login", wait_until="networkidle")

            # Login with retries
            login_success = False
            for login_attempt in range(3):
                try:
                    logger.info(f"Login attempt {login_attempt + 1}...")
                    page.get_by_placeholder("email").click()
                    page.get_by_placeholder("email").fill("team123@team123proton.com")
                    page.get_by_placeholder("password").click()
                    page.get_by_placeholder("password").fill("j8R@C#@!@35QE7^Tn8")
                    page.get_by_role("button", name="Login").click()
                    page.wait_for_load_state("networkidle")
                    login_success = True
                    break
                except Exception as e:
                    logger.error(f"Login attempt {login_attempt + 1} failed: {e}")
                    if login_attempt < 2:
                        page.reload()
                        time.sleep(2)
            if not login_success:
                raise Exception("Failed to login after multiple attempts")

            # Navigate to Analytics
            logger.info("Navigating to Analytics...")
            analytics_link = page.get_by_role("link", name=" Analytics")
            analytics_link.wait_for(state="visible", timeout=10000)
            analytics_link.click()
            page.wait_for_load_state("networkidle")

            # Go to Saved Reports tab
            logger.info("Opening Saved Reports...")
            saved_reports_tab = page.get_by_role("tab", name="Saved Reports")
            saved_reports_tab.wait_for(state="visible", timeout=10000)
            saved_reports_tab.click()
            page.wait_for_load_state("networkidle")

            # Open Traffic View (changed from Traffic View 1)
            logger.info("Opening Traffic View...")
            page.get_by_role("link", name=" Traffic View 1").click()
            page.wait_for_load_state("networkidle")
            time.sleep(3)  # Wait for report to load

            # Add Product (tracking2) dimension
            logger.info("Adding Product (tracking2) dimension...")
            page.get_by_role("link", name="Add Dimension").click()
            page.wait_for_timeout(2000)
            
            page.get_by_role("textbox", name="Select Next Dimension").click()
            page.wait_for_timeout(1000)
            
            page.get_by_role("option", name="Product (tracking2)").click()
            page.wait_for_load_state("networkidle")
            time.sleep(5)  # Wait for report to refresh with new dimension

            # Export the report
            logger.info("Initiating download...")
            more_options = page.get_by_role("button", name="More Options ")
            more_options.wait_for(state="visible", timeout=10000)
            more_options.click()
            page.wait_for_timeout(2000)
            with page.expect_download(timeout=30000) as download_info:
                logger.info("Pressed Export Report")
                export_link = page.get_by_role("link", name="Export Report")
                export_link.wait_for(state="visible", timeout=10000)
                export_link.click()
            download = download_info.value
            download.save_as(final_path)
            logger.info(f"✅ File downloaded and saved as: {final_path}")
            context.close()
            browser.close()
            return  # Success, exit the retry loop
        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {str(e)}")
            if attempt < max_retries:
                logger.info(f"Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                logger.error("All retry attempts failed")
                raise

def run_gf_project_4_notebook():
    notebook_path = "GF_Project_4.ipynb"
    output_path = "GF_Project_4_output.ipynb"
    try:
        pm.execute_notebook(
            notebook_path,
            output_path,
            kernel_name="python3",
            cwd=os.getcwd()
        )
        print("✅ GF Project 4 notebook executed successfully.")
        message = None
        with open(output_path, 'r', encoding='utf-8') as f:
            nb = nbformat.read(f, as_version=4)
        for cell in nb['cells']:
            if cell['cell_type'] == 'code' and 'print(output_message)' in cell.get('source', ''):
                for output in cell.get('outputs', []):
                    if 'text' in output:
                        message = output['text'].strip()
                        break
                    elif 'data' in output and 'text/plain' in output['data']:
                        message = output['data']['text/plain'].strip()
                        break
            if message:
                break
        if message:
            print(f"✅ Project 4 output_message extracted:\n{message}")
        else:
            print("⚠️ Warning: No output_message found in any print cell.")
        return True, output_path, message
    except Exception as e:
        import traceback
        traceback_str = traceback.format_exc()
        print(f"❌ GF Project 4 notebook failed:\n{traceback_str}")
        return False, traceback_str, None

def run_gf_project_5_notebook():
    notebook_path = "GF_Project_5.ipynb"
    output_path = "GF_Project_5_output.ipynb"
    try:
        pm.execute_notebook(
            notebook_path,
            output_path,
            kernel_name="python3",
            cwd=os.getcwd()
        )
        print("✅ GF Project 5 notebook executed successfully.")
        message = None
        with open(output_path, 'r', encoding='utf-8') as f:
            nb = nbformat.read(f, as_version=4)
        for cell in nb['cells']:
            if cell['cell_type'] == 'code' and 'print(output_message)' in cell.get('source', ''):
                for output in cell.get('outputs', []):
                    if 'text' in output:
                        message = output['text'].strip()
                        break
                    elif 'data' in output and 'text/plain' in output['data']:
                        message = output['data']['text/plain'].strip()
                        break
            if message:
                break
        if message:
            print(f"✅ Project 5 output_message extracted:\n{message}")
        else:
            print("⚠️ Warning: No output_message found in any print cell.")
        return True, output_path, message
    except Exception as e:
        import traceback
        traceback_str = traceback.format_exc()
        print(f"❌ GF Project 5 notebook failed:\n{traceback_str}")
        return False, traceback_str, None

def output_format_gf5(text):
    if not text:
        return text
    lines = text.split('\n')
    formatted_lines = []
    for line in lines:
        # Check if line contains "Number of customers" - always make it bold
        if "Number of customers" in line:
            formatted_lines.append(f"<b>{line}</b>")  # Make it bold
        # Check if line contains "ALERT" - always make these bold
        elif "ALERT" in line:
            formatted_lines.append(f"<b>{line}</b>")  # Make it bold
        # Check if line contains the specific words that should NOT be bold
        elif any(word in line for word in ["Initials", "Prepaid", "SUCAR"]):
            formatted_lines.append(line)  # Don't make it bold
        else:
            formatted_lines.append(f"<b>{line}</b>")  # Make it bold
    return '\n'.join(formatted_lines)

def send_TV_message_Project_5(chat_id, text, token):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML"
    }
    response = requests.post(url, data=data)
    print(response.text)


# =============== OLD SEQUENTIAL FUNCTIONS (DEPRECATED - KEPT FOR REFERENCE) ===============
# These functions are replaced by the parallel execution system above
# They are kept here for reference but should NOT be used

# def run_project_5_tasks(playwright):
#     try:
#         Playwright_GF_Project_5(playwright)
#         success, output_path, message = run_gf_project_5_notebook()
#         if success and message:
#             formatted_message = output_format_gf5(message)
#             print(f"🚨 Project 5 output_message:\n{formatted_message}")
#             try:
#                 send_TV_message_Project_5("-4873260773", formatted_message, "7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE")
#                 print("✅ Project 5 completed successfully")
#                 return True
#             except Exception as e:
#                 print(f"❌ Failed to send Project 5 message to Telegram: {e}")
#                 return False
#         else:
#             print("❌ Failed to get output_message from Project 5 notebook.")
#             return False
#     except Exception as e:
#         print(f"❌ Project 5 failed: {e}")
#         import traceback
#         traceback.print_exc()
#         return False

# def run_project_6_tasks(playwright):
#     try:
#         Playwright_GF_Project_6(playwright)
#         success, output_path, message = run_gf_project_6_notebook()
#         if success and message:
#             formatted_message = output_format_gf6(message)
#             print(f"🚨 Project 6 output_message:\n{formatted_message}")
#             try:
#                 send_TV_message_Project_5("-4933759782", formatted_message, "7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE")
#                 print("✅ Project 6 completed successfully")
#                 return True
#             except Exception as e:
#                 print(f"❌ Failed to send Project 6 message to Telegram: {e}")
#                 return False
#         else:
#             print("❌ Failed to get output_message from Project 6 notebook.")
#             return False
#     except Exception as e:
#         print(f"❌ Project 6 failed: {e}")
#         import traceback
#         traceback.print_exc()
#         return False

# def run_project_8_tasks():
#     print("🚀 [Project 8] Starting execution after Projects 5 & 6...")
#     try:
#         main_function_Project_8_GF()
#         print("✅ [Project 8] Completed successfully")
#         return True
#     except Exception as e:
#         print(f"❌ [Project 8] Failed: {e}")
#         import traceback
#         traceback.print_exc()
#         return False

# OLD SEQUENTIAL VERSION - REPLACED BY PARALLEL EXECUTION
# def main_function_Project_5():
#     max_retries = 3
#     retry_delay = 10  # seconds
#     # Check if it's a full hour (minute = 0) for Project 5
#     current_time = datetime.now(pytz.timezone('Europe/Lisbon'))
#     is_full_hour = current_time.minute == 0
#
#     print(f"🕐 Current time: {current_time.strftime('%H:%M')} - Full hour: {is_full_hour}")
#     project5_success = True  # Assume success if not running
#     project6_success = False
#     for attempt in range(1, max_retries + 1):
#         try:
#             if is_full_hour:
#                 print(f"🟢 Attempt {attempt}: Triggered Playwright function for Project 5 and 6")
#             else:
#                 print(f"🟢 Attempt {attempt}: Triggered Playwright function for Project 6 only (not full hour)")
#
#             with sync_playwright() as playwright:
#                 # Run Project 5 only on full hours
#                 if is_full_hour:
#                     project5_success = run_project_5_tasks(playwright)
#                 else:
#                     project5_success = True
#                 # Run Project 6 every time (both :00 and :30)
#                 project6_success = run_project_6_tasks(playwright)
#             # Check if we should retry or exit
#             if is_full_hour:
#                 if project5_success and project6_success:
#                     print("✅ Both Project 5 and Project 6 completed successfully")
#                     break
#                 else:
#                     raise Exception(f"Project failures - P5: {project5_success}, P6: {project6_success}")
#             else:
#                 if project6_success:
#                     print("✅ Project 6 completed successfully (Project 5 skipped - not full hour)")
#                     break
#                 else:
#                     raise Exception("Project 6 failed")
#         except Exception as e:
#             print(f"❌ Error in attempt {attempt}: {str(e)}")
#             import traceback
#             traceback.print_exc()
#             if attempt < max_retries:
#                 print(f"🔄 Retrying in {retry_delay} seconds...")
#                 time.sleep(retry_delay)
#             else:
#                 print("❌ All retry attempts failed")
#                 raise
#     # Run Project 8 if timing conditions are met (sequential after P5 & P6)
#     if should_run_project_8():
#         run_project_8_tasks()
#     else:
#         print("⏭️ [Project 8] Skipped due to timing conditions")
#     # Clean up files
#     current_dir = os.getcwd()
#     delete_unwanted_files(current_dir, ORIGINAL_FILES)

# Project 2
async def call_Project_2_GF_reply(update, context):
    chat_id = update.message.chat_id
    group_chat_name = update.message.chat.title if update.message.chat else None
    if group_chat_name not in group_chats_allowed:
        print("❌ Bot not allowed in this chat")
        return
    await context.bot.send_message(
        chat_id=chat_id,
        text="What date range would you like to consider? (Please reply to this message with the format MM/DD/YYYY - MM/DD/YYYY)"
    )





# ----------------------------------------------------------   GF PROJECT 6  -------------------------------------------------------------------------------------------------------------
def Playwright_GF_Project_6(playwright: Playwright) -> None:
    max_retries = 3
    retry_delay = 5  # seconds
    
    for attempt in range(max_retries):
        try:
            filename1 = "S1R1A1.csv"
            final_path1 = os.path.join(DOWNLOAD_DIR, filename1)
            filename2 = "S1R2+A1.csv"
            final_path2 = os.path.join(DOWNLOAD_DIR, filename2)
            filename3 = "S2R1A1.csv"
            final_path3 = os.path.join(DOWNLOAD_DIR, filename3)
            filename4 = "S2R2+A1.csv"
            final_path4 = os.path.join(DOWNLOAD_DIR, filename4)

            browser = playwright.chromium.launch(
                headless=False,
                args=BROWSER_ARGS
            )
            context = browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                accept_downloads=True
            )
            page = context.new_page()

            # --- First Report (S1R1A1) - GF URL ---
            print("Navigating to first report page (S1R1A1)...")
            page.goto("https://goldie.vrio.app/report/run/115/19", wait_until="load", timeout=120000)

            login_success = False
            for login_attempt in range(3):
                try:
                    print(f"Login attempt {login_attempt + 1}...")
                    page.get_by_placeholder("email").click()
                    page.get_by_placeholder("email").fill("team123@team123proton.com")
                    page.get_by_placeholder("password").click()
                    page.get_by_placeholder("password").fill("j8R@C#@!@35QE7^Tn8")
                    page.get_by_role("button", name="Login").click()
                    page.wait_for_load_state("networkidle")
                    login_success = True
                    break
                except Exception as e:
                    print(f"Login attempt {login_attempt + 1} failed: {e}")
                    if login_attempt < 2:
                        time.sleep(2)
            if not login_success:
                raise Exception("Failed to login after multiple attempts")

            # Ensure on report page after login
            print("Ensuring we are on the first report page after login...")
            page.goto("https://goldie.vrio.app/report/run/115/19", wait_until="load", timeout=120000)

            print("Waiting for 'More Options' button (S1R1A1)...")
            more_options = page.get_by_role("button", name="More Options ")
            more_options.wait_for(state="visible", timeout=10000)
            more_options.click()
            page.wait_for_timeout(2000)

            print("Initiating download for S1R1A1...")
            with page.expect_download(timeout=30000) as download_info:
                export_link = page.get_by_role("link", name="Export Report")
                export_link.wait_for(state="visible", timeout=10000)
                export_link.click()
            download = download_info.value
            download.save_as(final_path1)
            print(f"✅ File downloaded and saved as: {final_path1}")

            # --- Second Report (S1R2+A1) - GF URL ---
            print("Navigating to second report page (S1R2+A1)...")
            page.goto("https://goldie.vrio.app/report/run/116/19", wait_until="load", timeout=120000)

            print("Waiting for 'More Options' button (S1R2+A1)...")
            more_options = page.get_by_role("button", name="More Options ")
            more_options.wait_for(state="visible", timeout=10000)
            more_options.click()
            page.wait_for_timeout(2000)

            print("Initiating download for S1R2+A1...")
            with page.expect_download(timeout=30000) as download_info2:
                export_link = page.get_by_role("link", name="Export Report")
                export_link.wait_for(state="visible", timeout=10000)
                export_link.click()
            download2 = download_info2.value
            download2.save_as(final_path2)
            print(f"✅ File downloaded and saved as: {final_path2}")

            # --- Third Report (S2R1A1) - GF URL ---
            print("Navigating to third report page (S2R1A1)...")
            page.goto("https://goldie.vrio.app/report/run/117/19", wait_until="load", timeout=120000)

            print("Waiting for 'More Options' button (S2R1A1)...")
            more_options = page.get_by_role("button", name="More Options ")
            more_options.wait_for(state="visible", timeout=10000)
            more_options.click()
            page.wait_for_timeout(2000)

            print("Initiating download for S2R1A1...")
            with page.expect_download(timeout=30000) as download_info3:
                export_link = page.get_by_role("link", name="Export Report")
                export_link.wait_for(state="visible", timeout=10000)
                export_link.click()
            download3 = download_info3.value
            download3.save_as(final_path3)
            print(f"✅ File downloaded and saved as: {final_path3}")

            # --- Fourth Report (S2R2+A1) - GF URL ---
            print("Navigating to fourth report page (S2R2+A1)...")
            page.goto("https://goldie.vrio.app/report/run/118/19", wait_until="load", timeout=120000)

            print("Waiting for 'More Options' button (S2R2+A1)...")
            more_options = page.get_by_role("button", name="More Options ")
            more_options.wait_for(state="visible", timeout=10000)
            more_options.click()
            page.wait_for_timeout(2000)

            print("Initiating download for S2R2+A1...")
            with page.expect_download(timeout=30000) as download_info4:
                export_link = page.get_by_role("link", name="Export Report")
                export_link.wait_for(state="visible", timeout=10000)
                export_link.click()
            download4 = download_info4.value
            download4.save_as(final_path4)
            print(f"✅ File downloaded and saved as: {final_path4}")

            context.close()
            browser.close()
            return
        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {str(e)}")
            if attempt < max_retries - 1:
                print(f"Retrying in {retry_delay} seconds...")
                time.sleep(retry_delay)
            else:
                print("All retry attempts failed")
                raise

def run_gf_project_6_notebook():
    notebook_path = "GF_Project_6.ipynb"
    output_path = "GF_Project_6_output.ipynb"
    try:
        pm.execute_notebook(
            notebook_path,
            output_path,
            kernel_name="python3",
            cwd=os.getcwd()
        )
        print("✅ GF 6 notebook executed successfully.")
        message = None
        with open(output_path, 'r', encoding='utf-8') as f:
            nb = nbformat.read(f, as_version=4)
        for cell in nb['cells']:
            if cell['cell_type'] == 'code' and 'print(message)' in cell.get('source', ''):
                for output in cell.get('outputs', []):
                    if 'text' in output:
                        message = output['text'].strip()
                        break
                    elif 'data' in output and 'text/plain' in output['data']:
                        message = output['data']['text/plain'].strip()
                        break
            if message:
                break
        if message:
            print(f"✅ Project 6 message extracted:\n{message}")
        else:
            print("⚠️ Warning: No message found in any print cell.")
        return True, output_path, message
    except Exception as e:
        traceback_str = traceback.format_exc()
        print(f"❌ GF 6 notebook failed:\n{traceback_str}")
        return False, traceback_str, None

def output_format_gf6(text):
    """
    - First line is bold
    - All numbers, parentheses, and percent signs are bolded
    - If a line contains any of the file_names, that line is NOT bolded at all (even numbers etc)
    """
    if not text:
        return text

    file_names = ["S1R1A1", "S1R2+A1", "S2R1A1", "S2R2+A1"]

    lines = text.split('\n')
    formatted_lines = []

    # Regex for numbers (integers, decimals, negatives)
    number_pattern = re.compile(r'(-?\d+(?:\.\d+)?)')

    for i, line in enumerate(lines):
        if i == 0:
            formatted_lines.append(f"<b>{line}</b>")
        else:
            # If line contains any file_name, leave it as normal (no bold at all)
            if any(fn in line for fn in file_names):
                formatted_lines.append(line)
            else:
                # Bold numbers
                line = number_pattern.sub(r"<b>\1</b>", line)
                # Bold parentheses
                line = line.replace('(', '<b>(</b>').replace(')', '<b>)</b>')
                # Bold percent signs
                line = line.replace('%', '<b>%</b>')
                formatted_lines.append(line)

    return '\n'.join(formatted_lines)

async def handle_Project_6_GF(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle Project 6 processing."""
    try:
        chat_id = update.message.chat_id
        group_chat_name = update.message.chat.title if update.message.chat else None
        
        if group_chat_name not in group_chats_allowed:
            logger.warning(f"❌ Bot not allowed in chat: {group_chat_name}")
            return

        logger.info("🔄 Starting Project 6 processing...")
        await context.bot.send_message(chat_id=chat_id, text="🔄 Starting Project 6 processing...")

        # Run Playwright to download files
        with sync_playwright() as playwright:
            Playwright_GF_Project_6(playwright)
            
        # Run the notebook
        success, output_path, message = run_gf_project_6_notebook()
        
        if success and message:
            formatted_message = output_format_gf6(message)
            await context.bot.send_message(
                chat_id=chat_id,
                text=formatted_message,
                parse_mode='HTML'
            )
            logger.info("✅ Project 6 completed successfully")
        else:
            error_msg = "❌ Failed to process Project 6 data"
            await context.bot.send_message(chat_id=chat_id, text=error_msg)
            logger.error("❌ Project 6 processing failed")

    except Exception as e:
        import traceback
        error_msg = f"❌ Error in Project 6:\n{str(e)}\n\n{traceback.format_exc()}"
        logger.error(error_msg)
        await context.bot.send_message(chat_id=chat_id, text=error_msg)

#--- Project 7 - Export SS 
import requests
import asyncio
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

async def handle_exportss_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
      await send_campaign_poll(context=context, chat_id=update.message.chat_id)

# Playwright function 
CAMPAIGNS = {
    "nef": {
        "url": "https://nefertiti.vrio.app/auth/login",
        "email": "techteamintegrations@gmail.com",
        "password": "BRIGHTfreeDrag245$",
    },
    "kt": {
        "url": "https://kontiki.vrio.app/auth/login",
        "email": "techteamintegrations@gmail.com",
        "password": "KITErealSave456^",
    },
    "gf": {
        "url": "https://goldie.vrio.app/auth/login",
        "email": "techteamintegrations@gmail.com",
        "password": "GoldCOLDEasy123*",
    },
}

# ===== PATHS: save BESIDE THIS SCRIPT (no subfolder) =====


current_dir = os.getcwd()
# ===== PATHS: save BESIDE THIS SCRIPT (no subfolder) =====
try:
    BASE_DIR = Path(__file__).resolve().parent
except NameError:
    BASE_DIR = Path(os.getcwd())

# ===== CONFIG =====
BROWSER_ARGS = ["--start-maximized"]
MAX_RETRIES = 3
RETRY_DELAY = 5  # seconds

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)



def run(playwright: Playwright, campaign_key: str, current_date: str) -> None:
    if campaign_key not in CAMPAIGNS:
        raise ValueError(f"Unknown campaign '{campaign_key}'. Choose one of: {', '.join(CAMPAIGNS.keys())}")

    cfg = CAMPAIGNS[campaign_key]
    login_url = cfg["url"]; email = cfg["email"]; password = cfg["password"]
    
    output_filename = f"{campaign_key.upper()}_SS_export.csv"
    FINAL_PATH = BASE_DIR / output_filename

    logger.info(f"Script folder (BASE_DIR): {BASE_DIR}")
    logger.info(f"Will save to: {FINAL_PATH}")
    logger.info(f"Using campaign: {campaign_key} -> {login_url} ({email})")

    print(f"The current date is: {current_date}")

    def page_alive(p):
        try:
            return (p is not None) and (not p.is_closed())
        except Exception:
            return False

    def wait_spinners(p, appear_timeout=1500, disappear_timeout=15000):
        try:
            p.wait_for_selector(".loading, .spinner, [class*='loading'], [class*='spinner'], .fa-spinner, .loading-overlay, .progress, [class*='progress']",
                                state="visible", timeout=appear_timeout)
            logger.info("🔄 Loading detected")
            p.wait_for_selector(".loading, .spinner, [class*='loading'], [class*='spinner'], .fa-spinner, .loading-overlay, .progress, [class*='progress']",
                                state="hidden", timeout=disappear_timeout)
            logger.info("✅ Loading finished")
        except Exception:
            pass
        p.wait_for_load_state("networkidle", timeout=10000)

    def find_date_input_on_page_or_frames(p):
        selectors = [
            "#rb_date_range",
            "input[placeholder*='date']",
            "input[name*='date']",
            ".date-input",
            "[data-testid='date-input']",
        ]
        # Try main page first
        for sel in selectors:
            try:
                loc = p.locator(sel)
                loc.wait_for(state="visible", timeout=2000)
                return loc
            except Exception:
                pass
        # Then search iframes
        for f in p.frames:
            if f == p.main_frame:
                continue
            for sel in selectors:
                try:
                    loc = f.locator(sel)
                    loc.wait_for(state="visible", timeout=2000)
                    return loc
                except Exception:
                    pass
        return None

    for attempt in range(1, MAX_RETRIES + 1):
        browser = None
        context = None
        page = None
        try:
            logger.info(f"🟢 Attempt {attempt}: Starting automation...")
            browser = playwright.chromium.launch(headless=False, args=BROWSER_ARGS)
            context = browser.new_context(viewport={"width": 1920, "height": 1080}, accept_downloads=True)
            context.set_default_timeout(20000)
            page = context.new_page()

            # Login
            logger.info("Navigating to login page...")
            page.goto(login_url, timeout=30000, wait_until="domcontentloaded")

            login_success = False
            for login_attempt in range(3):
                try:
                    logger.info(f"Login attempt {login_attempt + 1}...")
                    page.get_by_placeholder("email").click()
                    page.get_by_placeholder("email").fill(email)
                    page.get_by_placeholder("password").click()
                    page.get_by_placeholder("password").fill(password)
                    page.get_by_role("button", name="Login").click()
                    page.wait_for_load_state("networkidle", timeout=20000)
                    page.get_by_role("link", name=" Analytics").wait_for(state="visible", timeout=15000)
                    login_success = True
                    break
                except Exception as e:
                    logger.error(f"Login attempt {login_attempt + 1} failed: {e}")
                    if login_attempt < 2:
                        page.reload(); time.sleep(2)
            if not login_success:
                raise Exception("Failed to login after multiple attempts")

            # Analytics (some UIs open in same tab; keep it simple)
            logger.info("Navigating to Analytics...")
            page.get_by_role("link", name=" Analytics").click()
            wait_spinners(page)

            # SS - Monthly Approvals — may open a NEW TAB
            logger.info("Opening SS - Monthly Approvals...")
            new_page = None
            try:
                with context.expect_page(timeout=5000) as new_page_info:
                    page.get_by_role("link", name=" SS - Monthly Approvals").click()
                new_page = new_page_info.value
                page = new_page
                logger.info("🪟 Report opened in a new tab, switched to it.")
            except Exception:
                logger.info("↪️ Report opened in the same tab.")
                # same page; continue

            if not page_alive(page):
                raise Exception("Report page not available after navigation")

            # Ensure report loaded before interacting
            try:
                page.get_by_role("button", name="More Options ").wait_for(state="visible", timeout=20000)
                logger.info("✅ Page structure loaded (More Options visible).")
            except Exception as e:
                logger.warning(f"⚠️ More Options not immediately visible: {e}")
            wait_spinners(page)

            # ---------------------- DATE RANGE SELECTION ----------------------
            logger.info(f"Selecting date range: {current_date}")
            date_input = find_date_input_on_page_or_frames(page)
            if date_input is None:
                raise Exception("Could not find a date input (page or iframes).")

            # Clear robustly then human-type
            try:
                date_input.click()
                try: date_input.press("Control+A")
                except Exception: pass
                try: date_input.press("Backspace")
                except Exception: pass
                try: date_input.fill("")  # some masks accept this
                except Exception: pass

                for ch in current_date:
                    date_input.type(ch, delay=100)
                date_input.press("Tab")

                # Verify
                try:
                    val = date_input.input_value()
                except Exception:
                    val = ""
                if val.replace(" ", "")[:len(current_date.replace(" ", ""))] != current_date.replace(" ", ""):
                    raise Exception(f"Date input mismatch. Expected '{current_date}', got '{val}'")
                logger.info(f"✅ Date input set: {val}")
            except Exception as e:
                raise Exception(f"Date selection failed: {e}")

            # Wait for refresh triggered by date change
            wait_spinners(page)

            # ---------------------- EXPORT (AFTER DATE APPLIED) ----------------------
            # Clean overwrite
            try:
                FINAL_PATH.unlink(missing_ok=True)
            except Exception as e:
                logger.warning(f"Could not remove existing {FINAL_PATH.name}: {e}")

            logger.info("Opening More Options…")
            more_btn = None
            try:
                more_btn = page.get_by_role("button", name="More Options ")
                more_btn.wait_for(state="visible", timeout=4000)
            except Exception:
                more_btn = page.get_by_role("button", name="More Options ")
                more_btn.wait_for(state="visible", timeout=6000)
            more_btn.click()
            page.wait_for_timeout(500)

            logger.info("Initiating download…")
            with page.expect_download(timeout=30000) as download_info:
                export_link = page.get_by_role("link", name="Export Report")
                export_link.wait_for(state="visible", timeout=8000)
                export_link.click()

            download = download_info.value
            download.save_as(str(FINAL_PATH))
            logger.info(f"✅ File downloaded and saved as: {FINAL_PATH}")

            # tidy
            context.close(); browser.close()
            return

        except Exception as e:
            logger.error(f"Attempt {attempt} failed: {str(e)}")
            try:
                if context: context.close()
            except Exception: pass
            try:
                if browser: browser.close()
            except Exception: pass
            if attempt < MAX_RETRIES:
                logger.info(f"Retrying in {RETRY_DELAY} seconds...")
                time.sleep(RETRY_DELAY)
            else:
                logger.error("All retry attempts failed")
                raise

# We create a list of the open poll message ids to keep track 
open_poll_message_ids = set()

async def send_campaign_poll(context: ContextTypes.DEFAULT_TYPE = None, chat_id: int = None, 
                           campaign_names: list = None, question: str = None):
    """
    Sends a poll-like message with inline keyboard buttons for campaign selection.
    
    Args:
        context: Telegram bot context (optional if using bot directly)
        chat_id: Target chat ID where the poll will be sent
        campaign_names: List of campaign names (default: ["NEF", "GF", "KT"])
        question: Poll question (default: "Please select the campaign in question:")
    
    Returns:
        Message object if successful, None if failed
    """
    
    # Default values
    if campaign_names is None:
        campaign_names = ["NEF", "GF", "KT"]
    
    if question is None:
        question = "Please select the campaign in question:"
    
    # Get bot token and chat ID from environment or config
    BOT_TOKEN = "7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE"
    if chat_id is None:
        chat_id = "-4865112361"
    
    # Create inline keyboard buttons
    keyboard = []
    for campaign in campaign_names:
        # Each button will send callback data when pressed
        button = InlineKeyboardButton(
            text=f"{campaign}", 
            callback_data=f"campaign_{campaign.lower()}"
        )
        keyboard.append([button])  # Each button on its own row
    
    # Create the inline keyboard markup
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Create the poll message text
    poll_text = f"🗳️ <b>Campaign Selection</b>\n\n{question}"
    
    try:
        # Use context bot if available, otherwise create new bot instance
        if context:
            bot = context.bot
        else:
            bot = Bot(token=BOT_TOKEN)
        
        # Send the message with inline keyboard
        message = await bot.send_message(
            chat_id=chat_id,
            text=poll_text,
            parse_mode="HTML",
            reply_markup=reply_markup
        )
        
        open_poll_message_ids.add(message.message_id)
        print(f"The open poll ids are here: {open_poll_message_ids}")
        print(f"✅ Campaign poll sent to chat {chat_id}")
        return message
        
    except Exception as e:
        print(f"❌ Error sending campaign poll: {e}")
        return None
# Define conversation states
WAITING_FOR_DATE_RANGE = 1


async def handle_poll_interactions(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
      """Track and handle all poll interactions."""
      query = update.callback_query
      if not query:  # if the handler fires on a non-callback update for any reason
          return

      # Always answer quickly so Telegram stops the loading spinner
      await query.answer()

      data = query.data
      print(query)
      print("#######################################")
      print(f"The button pressed was: {data}")
      campaign_name = data
      print(f"The campaign name is {campaign_name}")

      # We create a dictionary of the campaigns
      dict_campaigns = {
          "campaign_nef": "nef",
          "campaign_kt":  "kt",
          "campaign_gf":  "gf",
      }

      # Delete the poll message from the open poll message ids and from the chat
      if query.message.message_id in open_poll_message_ids:
          open_poll_message_ids.remove(query.message.message_id)
          print(f"The open poll ids are here: {open_poll_message_ids}")
          await query.message.delete()
          print("✅ Poll message deleted from chat")
      else:
          print("❌ Poll already used or expired")

      # Store campaign info for later use
      context.user_data['selected_campaign'] = dict_campaigns[data]

      # Send a message in chat that the campaign has been chosen and we are getting the data
      await context.bot.send_message(
          chat_id=query.message.chat_id,
          text=f"✅ The campaign {campaign_name.split('_')[1].upper()} has been chosen."
      )

      # Ask user for date range
      await context.bot.send_message(
          chat_id=query.message.chat_id,
          text="Which date range would you like to consider? (Please reply to this message with the format MM/DD/YYYY - MM/DD/YYYY)"     
      )

      return WAITING_FOR_DATE_RANGE
async def handle_date_range_reply(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
      """Handle the date range reply."""
      date_range = update.message.text
      campaign_key = context.user_data['selected_campaign']
      chat_id = update.message.chat_id
      current_date = datetime.now()

      # Format validation (same as Project 2)
      if not re.match(r'^\d{2}/\d{2}/\d{4} - \d{2}/\d{2}/\d{4}$', date_range):
          await context.bot.send_message(
              chat_id=chat_id,
              text="❌ Invalid date range format. Please reply again using the format MM/DD/YYYY -      MM/DD/YYYY"
          )
          return WAITING_FOR_DATE_RANGE

      # Date validation (same as Project 2)
      start_date, end_date = date_range.split(" - ")
      if not is_valid_date(start_date, end_date):
          await context.bot.send_message(
              chat_id=chat_id,
              text="❌ Invalid dates provided. Please make sure both dates are valid. Please reply again."
          )
          return WAITING_FOR_DATE_RANGE

      start_dt = datetime.strptime(start_date, "%m/%d/%Y")
      end_dt = datetime.strptime(end_date, "%m/%d/%Y")

      # Various validations (future dates, order, 6-month limit)
      if start_dt > end_dt:
          await context.bot.send_message(
              chat_id=chat_id,
              text="❌ Start date must be before end date. Please reply again."
          )
          return WAITING_FOR_DATE_RANGE

      if start_dt > current_date or end_dt > current_date:
          await context.bot.send_message(
              chat_id=chat_id,
              text="❌ Date range cannot be in the future. Please reply again."
          )
          return WAITING_FOR_DATE_RANGE

      six_months_ago = current_date - relativedelta(months=6)
      if start_dt < six_months_ago or end_dt < six_months_ago:
          await context.bot.send_message(
              chat_id=chat_id,
              text="❌ Date range cannot be more than 6 months ago. Please reply again."
          )
          return WAITING_FOR_DATE_RANGE

      # Success path
      await context.bot.send_message(
          chat_id=chat_id,
          text="✔ Date range is valid, fetching data for the selected campaign..."
      )

      clean_date_range = date_range

      # Run playwright
      def run_playwright_sync(campaign_key, current_date=None):
          with sync_playwright() as playwright:
              run(playwright, campaign_key, current_date)

      loop = asyncio.get_event_loop()
      await loop.run_in_executor(None, run_playwright_sync, campaign_key, clean_date_range)

      # Check and send file
      output_filename = f"{campaign_key.upper()}_SS_export.csv"
      final_path = os.path.join(os.getcwd(), output_filename)

      if os.path.exists(final_path):
          await context.bot.send_document(
              chat_id=update.message.chat_id,
              document=open(final_path, 'rb')
          )
          # Clean up unwanted files after sending
          current_dir = os.getcwd()
          delete_unwanted_files(current_dir, ORIGINAL_FILES)
      else:
          await update.message.reply_text("❌ File not downloaded")

      return ConversationHandler.END

# ----------------------------------------------------------------- GOLDFINGER PROJECT 8 (CRSCR) -------------------------------------------------------------------------------------------------------------

def should_run_project_8():
    """Allow execution only within ±3 minutes of the NY trigger slots."""
    us_tz = pytz.timezone("US/Eastern")
    current_time = datetime.now(us_tz)
    current_hour = current_time.hour
    current_minute = current_time.minute

    # Target times: 9, 12, 15, 18, 21, fallback slot 18:37
    target_times = [(9, 0), (12, 0), (15, 0), (18, 0), (21, 0)]

    for target_hour, target_minute in target_times:
        current_total_minutes = current_hour * 60 + current_minute
        target_total_minutes = target_hour * 60 + target_minute
        time_diff = abs(current_total_minutes - target_total_minutes)

        if time_diff <= 3:
            print(f"✅ [Project 8] Time check passed: {current_time.strftime('%H:%M')} US Eastern")
            return True

    print(f"⏭️ [Project 8] Skipping: {current_time.strftime('%H:%M')} US Eastern not within 3min of target times")
    return False

def output_format_gf8(text):
    """Make the entire message bold."""
    if not text:
        return text

    return f"<b>{text}</b>"

def send_telegram_message_project8_pin(text, chat_id=-4857866102, token="7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE"):
    """Send a message and return (success, telegram_result)."""
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
    }

    try:
        response = requests.post(url, data=data)
        response_data = response.json()
        print(f"Message sent to Telegram: {response.status_code}")

        if response.status_code == 200 and response_data.get("ok"):
            return True, response_data.get("result")
        print(f"Error sending message: {response_data}")
        return False, None
    except Exception as exc:
        print(f"Exception sending message: {exc}")
        return False, None

def pin_message_project8(token, chat_id, message_id):
    """Pin a Telegram message by id."""
    url = f"https://api.telegram.org/bot{token}/pinChatMessage"
    response = requests.post(url, data={"chat_id": chat_id, "message_id": message_id})
    result = response.json()
    if not result.get("ok", False):
        print(f"Pin error: {result}")
    return result.get("ok", False)

def Project_8_logic():
    """Load the SUCAR export, compute weighted metrics, and return the message."""
    try:
        if sys.platform.startswith("win") and hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")

        current_dir = os.getcwd()
        target_file = None
        for filename in os.listdir(current_dir):
            if "AI_-_UCA_SUCAR_EXPORT" in filename:
                target_file = filename
                break

        if target_file is None:
            print("No file found with 'AI_-_UCA_SUCAR_EXPORT' in the name")
            return None

        print(f"Found file: {target_file}")
        file_path = os.path.join(current_dir, target_file)
        df = pd.read_csv(file_path)
        print(f"Successfully imported dataframe with {len(df)} rows")

        df_filtered = df[df["Item"].isin(["DP1 V3", "DP1 V4"])].copy()
        print(f"After filtering for Item = 'DP1 V3': {len(df_filtered)} rows")

        df_filtered = df_filtered[~df_filtered["Item"].str.contains("PP", case=False, na=False)].copy()
        print(f"After removing rows with 'Prepaid' in Campaign: {len(df_filtered)} rows")

        if len(df_filtered) == 0:
            print("No rows remaining after filtering")
            return None

        df_filtered["Successful Charges"] = df_filtered["Successful Charges"].astype(str).str.replace(",", "")
        df_filtered["Successful Charges"] = pd.to_numeric(df_filtered["Successful Charges"], errors="coerce")

        df_filtered["Success Unique Cycle Attempt Rate"] = (
            df_filtered["Success Unique Cycle Attempt Rate"]
            .astype(str)
            .str.replace(",", "")
            .str.replace("%", "")
        )
        df_filtered["Success Unique Cycle Attempt Rate"] = pd.to_numeric(
            df_filtered["Success Unique Cycle Attempt Rate"], errors="coerce"
        )

        df_filtered["Unique Cycle Attempts"] = df_filtered["Unique Cycle Attempts"].astype(str).str.replace(",", "")
        df_filtered["Unique Cycle Attempts"] = pd.to_numeric(df_filtered["Unique Cycle Attempts"], errors="coerce")

        valid_rows = df_filtered[df_filtered["Successful Charges"] > 0].copy()
        if len(valid_rows) == 0:
            print("No rows with Successful Charges > 0 found")
            return None

        total_weights = valid_rows["Successful Charges"].sum()
        total_uca = valid_rows["Unique Cycle Attempts"].sum() #New ting 
        weighted_sucar = (valid_rows["Success Unique Cycle Attempt Rate"] * valid_rows["Successful Charges"]).sum() / total_weights

        # Note: Changed from KT: to GF: for Goldfinger
        text_message = f"GF:\nUCA = {int(total_uca)}\nSUCAR = {weighted_sucar:.2f}%\n"
        print(text_message)
        return text_message

    except Exception as exc:
        print(f"Error occurred: {exc}")
        import traceback
        traceback.print_exc()
        return None

async def Playwright_GF_Project_8_async():
    """Automate the Vrio export for Project 8 using GF credentials."""
    max_retries = 3
    retry_delay = 5

    for attempt in range(max_retries):
        try:
            filename = f"AI_-_UCA_SUCAR_EXPORT_{datetime.now().strftime('%Y-%m-%d')}.csv"
            final_path = os.path.join(DOWNLOAD_DIR, filename)

            async with async_playwright() as playwright:
                browser_args = BROWSER_ARGS.copy() if IS_SERVER else []
                if IS_SERVER:
                    browser_args = [arg for arg in browser_args if not arg.startswith("--remote-debugging-port")]
                    browser_args.append("--remote-debugging-port=9224")

                browser = await playwright.chromium.launch(headless=False, args=browser_args)
                context = await browser.new_context(
                    viewport={"width": 1920, "height": 1080},
                    accept_downloads=True,
                )
                page = await context.new_page()

                print("[Project 8] Navigating to login page…")
                await page.goto("https://goldie.vrio.app/auth/login", wait_until="networkidle")

                login_success = False
                for login_attempt in range(3):
                    try:
                        print(f"[Project 8] Login attempt {login_attempt + 1}…")
                        await page.get_by_placeholder("email").click()
                        await page.get_by_placeholder("email").fill("team123@team123proton.com")
                        await page.get_by_placeholder("password").click()
                        await page.get_by_placeholder("password").fill("j8R@C#@!@35QE7^Tn8")
                        await page.get_by_role("button", name="Login").click()
                        await page.wait_for_load_state("networkidle")
                        login_success = True
                        break
                    except Exception as exc:
                        print(f"[Project 8] Login attempt {login_attempt + 1} failed: {exc}")
                        if login_attempt < 2:
                            await asyncio.sleep(2)

                if not login_success:
                    raise Exception("Failed to login after multiple attempts")

                print("[Project 8] Navigating to Analytics…")
                analytics_link = page.get_by_role("link", name=" Analytics")
                await analytics_link.wait_for(state="visible", timeout=10000)
                await analytics_link.click()
                await page.wait_for_load_state("networkidle")

                print("[Project 8] Opening Saved Reports…")
                saved_reports_tab = page.get_by_role("tab", name="Saved Reports")
                await saved_reports_tab.wait_for(state="visible", timeout=10000)
                await saved_reports_tab.click()
                await page.wait_for_load_state("networkidle")

                print("[Project 8] Opening Traffic View…")
                traffic_view_link = page.get_by_role("link", name=" Traffic View 1")
                await traffic_view_link.wait_for(state="visible", timeout=10000)
                await traffic_view_link.click()
                await page.wait_for_load_state("networkidle")
                await page.wait_for_timeout(5000)

                print("[Project 8] Adding AFFID dimension…")
                try:
                    add_dimension_button = page.get_by_role("link", name="Add Dimension")
                    await add_dimension_button.wait_for(state="visible", timeout=10000)
                    await add_dimension_button.click()
                    await page.wait_for_timeout(2000)

                    dimension_selector = page.get_by_role("textbox", name="Select Next Dimension")
                    await dimension_selector.wait_for(state="visible", timeout=10000)
                    await dimension_selector.click()
                    await page.wait_for_timeout(2000)

                    affid_option = page.get_by_role("option", name="AFFID (tracking1)")
                    await affid_option.wait_for(state="visible", timeout=10000)
                    await affid_option.click()
                    await page.wait_for_timeout(3000)
                    print("✅ [Project 8] Dimension addition completed successfully")
                except Exception as exc:
                    print(f"⚠️ [Project 8] Warning: Failed to add dimension: {exc}")
                    print("[Project 8] Continuing with export process…")

                print("[Project 8] Initiating download…")
                # Wait for page to be fully loaded before export
                await page.wait_for_load_state("networkidle", timeout=20000)

                more_options = page.get_by_role("button", name="More Options ")
                await more_options.wait_for(state="visible", timeout=15000)
                await more_options.click()
                await page.wait_for_timeout(3000)  # Increased wait time

                # Start download expectation before clicking export
                async with page.expect_download(timeout=60000) as download_info:  # Increased timeout
                    print("[Project 8] Clicking Export Report...")
                    export_link = page.get_by_role("link", name="Export Report")
                    await export_link.wait_for(state="visible", timeout=15000)
                    await export_link.wait_for(state="attached", timeout=5000)  # Ensure fully loaded
                    await export_link.click()
                    print("[Project 8] Export Report clicked, waiting for download...")

                download = await download_info.value
                await download.save_as(final_path)
                print(f"✅ [Project 8] File downloaded and saved as: {final_path}")

                await context.close()
                await browser.close()
                return

        except Exception as exc:
            print(f"[Project 8] Attempt {attempt + 1} failed: {exc}")
            if attempt < max_retries - 1:
                print(f"[Project 8] Retrying in {retry_delay} seconds…")
                await asyncio.sleep(retry_delay)
            else:
                print("[Project 8] All retry attempts failed")
                raise

def main_function_Project_8_GF():
    """Top-level workflow for Project 8: Playwright → process → Telegram."""
    max_retries = 3
    retry_delay = 10

    BOT_TOKEN = "7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE"
    TARGET_CHAT_ID = -4857866102

    for attempt in range(1, max_retries + 1):
        try:
            print(f"🟢 [Project 8] Attempt {attempt}: Starting Project 8 execution")
            asyncio.run(Playwright_GF_Project_8_async())

            file_found = False
            for file in os.listdir(os.getcwd()):
                if "AI_-_UCA_SUCAR_EXPORT" in file:
                    print(f"📁 [Project 8] Processing file: {file}")

                    text_message = Project_8_logic()
                    if text_message:
                        formatted_message = output_format_gf8(text_message)
                        print(f"🚨 [Project 8] output_message:\n{formatted_message}")

                        ny_tz = pytz.timezone("US/Eastern")
                        now = datetime.now(ny_tz)
                        if now.hour == 23 and now.minute >= 58:
                            while True:
                                now = datetime.now(ny_tz)
                                if now.hour == 0 and now.minute == 0:
                                    success, result = send_telegram_message_project8_pin(formatted_message, TARGET_CHAT_ID, BOT_TOKEN)
                                    print(f"Send success: {success}")
                                    if success and result:
                                        chat_id = result["chat"]["id"]
                                        message_id = result["message_id"]
                                        pin_result = pin_message_project8(BOT_TOKEN, chat_id, message_id)
                                        print(f"Pin result: {pin_result}")
                                    else:
                                        print("Failed to send message, cannot pin")
                                    break
                                time.sleep(0.5)
                        else:
                            try:
                                send_TV_message_Project_5(TARGET_CHAT_ID, formatted_message, BOT_TOKEN)
                                print("✅ [Project 8] Message sent to Telegram successfully")
                            except Exception as exc:
                                print(f"❌ [Project 8] Failed to send message to Telegram: {exc}")
                    else:
                        print("❌ [Project 8] Failed to process data from downloaded file")
                        raise Exception("No data processed from file")

                    file_found = True
                    break

            if not file_found:
                print("❌ [Project 8] No downloaded file found")
                raise Exception("No AI_-_UCA_SUCAR_EXPORT file found")

            print("✅ [Project 8] Completed successfully")
            break
        except Exception as exc:
            print(f"❌ [Project 8] Error in attempt {attempt}: {exc}")
            import traceback
            traceback.print_exc()
            if attempt < max_retries:
                print(f"🔄 [Project 8] Retrying in {retry_delay} seconds…")
                time.sleep(retry_delay)
            else:
                print("❌ [Project 8] All retry attempts failed")
                raise

    # Clean up files
    current_dir = os.getcwd()
    delete_unwanted_files(current_dir, ORIGINAL_FILES)
    print("✅ [Project 8] Cleanup completed")

# ----------------------------------------------------------------- Message Handlers -------------------------------------------------------------------------------------------------------------
def run_GF_project_notebook2():
    notebook_path = "GF_Project_2.ipynb"
    output_path = "GF_Project_2_output.ipynb"
    try:
        pm.execute_notebook(
            notebook_path,
            output_path,
            kernel_name="python3",
            cwd=os.getcwd()
        )
        print("✅ KT 2 notebook executed successfully.")
        message = None
        with open(output_path, 'r', encoding='utf-8') as f:
            nb = nbformat.read(f, as_version=4)
        for cell in nb['cells']:
            if cell['cell_type'] == 'code' and 'print(final_report)' in cell.get('source', ''):
                for output in cell.get('outputs', []):
                    if 'text' in output:
                        message = output['text'].strip()
                        break
                    elif 'data' in output and 'text/plain' in output['data']:
                        message = output['data']['text/plain'].strip()
                        break
            if message:
                break
        if message:
            print(f"✅ Message extracted:\n{message}")
        else:
            print("⚠️ Warning: No message found in any print(message) cell.")
        return True, output_path, message
    except Exception as e:
        traceback_str = traceback.format_exc()
        print(f"❌ KT notebook failed:\n{traceback_str}")
        return False, traceback_str, None

def output_format_gf2(text):
    if not text:
        return text
    lines = text.split('\n')
    formatted_lines = []
    
    for i, line in enumerate(lines):
        if i == 0:
            # Bold the first line
            formatted_lines.append(f"<b>{line}</b>")
        elif ":" in line and "customers" in line.lower():
            # Bold everything after ":" and before "customers"
            colon_index = line.find(":")
            customers_index = line.lower().find("customers")
            
            if colon_index != -1 and customers_index != -1 and colon_index < customers_index:
                before_colon = line[:colon_index + 1]  # Include the colon
                after_colon_before_customers = line[colon_index + 1:customers_index]
                after_customers = line[customers_index:]
                formatted_line = f"{before_colon}<b>{after_colon_before_customers}</b>{after_customers}"
                formatted_lines.append(formatted_line)
            else:
                formatted_lines.append(line)
        else:
            formatted_lines.append(line)
    
    return '\n'.join(formatted_lines)

async def send_long_message(context, chat_id, text, max_length=4096):
    """
    Splits and sends a long message across multiple Telegram messages.
    Ensures HTML tags are not broken across message boundaries.
    
    Args:
        context: Telegram bot context
        chat_id: Target chat ID
        text: The text to send
        max_length: Maximum length per message (Telegram limit is 4096)
    """
    if len(text) <= max_length:
        # Message is short enough, send as single message
        await context.bot.send_message(
            chat_id=chat_id,
            text=text,
            parse_mode="HTML"
        )
        return
    
    # Split the message into chunks, being careful with HTML tags
    messages = []
    current_message = ""
    lines = text.split('\n')

async def Playwright_Vrio_GF_Project_2_async(playwright, current_date):
    max_retries = 3
    retry_delay = 5  # seconds

    filename = f"GF_Affiliate_PnL_Export_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.csv"
    final_path = os.path.join(DOWNLOAD_DIR, filename)

    for attempt in range(1, max_retries + 1):
        browser = None
        context = None
        try:
            print(f"🟢 Attempt {attempt}: Starting GF Affiliate P&L data extraction...")
            
            browser = await playwright.chromium.launch(
                headless=False,
                args=[
                    '--no-sandbox',
                    '--disable-dev-shm-usage',
                    '--disable-gpu',
                    '--disable-web-security',
                    '--disable-extensions',
                    '--disable-plugins',
                    '--remote-debugging-port=9222',
                    '--disable-features=VizDisplayCompositor',
                    '--disable-software-rasterizer',
                    '--disable-default-apps',
                    '--disable-sync',
                    '--disable-translate',
                    '--hide-scrollbars',
                    '--metrics-recording-only',
                    '--mute-audio',
                    '--no-first-run',
                    '--safebrowsing-disable-auto-update'
                ] if IS_SERVER else [
                    '--disable-dev-shm-usage',
                    '--no-sandbox',
                    '--disable-setuid-sandbox',
                    '--disable-gpu'
                ]
            )
            
            context = await browser.new_context(
                viewport={'width': 1920, 'height': 1080},
                accept_downloads=True
            )
            page = await context.new_page()

            # Go directly to the report page
            print("Navigating to GF Affiliate P&L report page...")
            await page.goto("https://goldie.vrio.app/report/run/106/171", wait_until="networkidle")

            # Login with retry logic
            login_success = False
            for login_attempt in range(3):
                try:
                    print(f"Login attempt {login_attempt + 1}...")
                    await page.get_by_placeholder("email").click()
                    await page.get_by_placeholder("email").fill("team123@team123proton.com")
                    await page.get_by_placeholder("password").click()
                    await page.get_by_placeholder("password").fill("j8R@C#@!@35QE7^Tn8")
                    await page.get_by_role("button", name="Login").click()
                    await page.wait_for_load_state("networkidle")
                    login_success = True
                    break
                except Exception as e:
                    print(f"Login attempt {login_attempt + 1} failed: {e}")
                    if login_attempt < 2:
                        await page.reload()
                        await page.wait_for_load_state("networkidle", timeout=10000)
            
            if not login_success:
                raise Exception("Failed to login after multiple attempts")

            # Ensure we're on the report page after login
            print("Ensuring we're on the report page after login...")
            await page.goto("https://goldie.vrio.app/report/run/106/171", wait_until="networkidle")
            
            # Wait for report to fully load with proper detection
            print("Waiting for report to load completely...")
            
            # Wait for More Options button to appear (indicates page is loaded)
            try:
                await page.get_by_role("button", name="More Options ").wait_for(state="visible", timeout=20000)
                print("✅ More Options button found - page structure loaded")
            except Exception as e:
                print(f"⚠️ More Options button not found: {e}")
            
            # Wait for any loading spinners to disappear
            loading_selectors = [
                ".loading", ".spinner", "[class*='loading']", "[class*='spinner']", ".fa-spinner",
                ".loading-overlay", ".progress", "[class*='progress']"
            ]
            for selector in loading_selectors:
                try:
                    await page.wait_for_selector(selector, state="hidden", timeout=3000)
                    print(f"✅ Loading indicator {selector} disappeared")
                except:
                    pass  # Loading indicator might not exist
            
            # Wait for report data elements to be visible with better detection
            print("Waiting for report data to appear...")
            data_selectors = [
                "table tbody tr", "table", ".report-table", ".data-table", 
                "[class*='table']", ".chart", "[class*='chart']", 
                ".report-content", "[class*='report']", ".data-row"
            ]
            
            data_found = False
            for selector in data_selectors:
                try:
                    await page.wait_for_selector(selector, state="visible", timeout=8000)
                    print(f"✅ Report data element found: {selector}")
                    data_found = True
                    break
                except:
                    continue
            
            if not data_found:
                print("⚠️ Warning: Could not find specific data elements, proceeding anyway...")
            
            # Wait for network to be idle (all requests completed)
            await page.wait_for_load_state("networkidle", timeout=10000)
            print("✅ Report loading complete")

            # --- Date Range Selection (Human-like) ---
            print(f"Selecting date range: {current_date}")
            try:
                # Look for date input field (common selectors)
                date_selectors = [
                    "#rb_date_range",
                    "input[placeholder*='date']",
                    "input[name*='date']",
                    ".date-input",
                    "[data-testid='date-input']"
                ]
                
                date_input_found = False
                for selector in date_selectors:
                    try:
                        date_input = page.locator(selector)
                        await date_input.wait_for(state="visible", timeout=5000)
                        await date_input.click()
                        await date_input.fill("")  # Clear the input field
                        await date_input.type(current_date, delay=100)  # Human-like typing
                        await date_input.press("Tab")  # Move focus away
                        
                        # Verify the date was actually set
                        try:
                            input_value = await date_input.input_value()
                            if current_date in input_value or input_value in current_date:
                                print(f"✅ Date input successfully filled: {input_value}")
                            else:
                                print(f"⚠️ Date may not have been set correctly. Expected: {current_date}, Got: {input_value}")
                        except:
                            print(f"✅ Date input filled with: {current_date}")
                        
                        date_input_found = True
                        break
                    except Exception as e:
                        print(f"Date selector {selector} failed: {e}")
                        continue
                
                if not date_input_found:
                    print("⚠️ Warning: Could not find date input field, proceeding with default date range")
                else:
                    # Wait for date processing and data refresh (only if date was changed)
                    print("Waiting for date selection to process...")
                    
                    # Wait for any loading indicators to appear and disappear after date change
                    try:
                        # Check if loading appears first
                        await page.wait_for_selector(".loading, .spinner, [class*='loading']", state="visible", timeout=2000)
                        print("🔄 Date processing detected")
                        # Then wait for it to disappear
                        await page.wait_for_selector(".loading, .spinner, [class*='loading']", state="hidden", timeout=10000)
                        print("✅ Date processing loading complete")
                    except:
                        # If no loading indicator, just wait for network idle
                        await asyncio.sleep(2)  # Brief wait for any processing to start
                    
                    # Wait for data to refresh after date change
                    await page.wait_for_load_state("networkidle", timeout=10000)
                    print("✅ Date processing complete")
                
            except Exception as e:
                print(f"⚠️ Date selection failed: {e}, proceeding with default range")

            # --- Final check before export ---
            print("Performing final checks before download...")
            await page.wait_for_load_state("networkidle", timeout=10000)
            
            # --- Export the report ---
            print("Initiating download...")
            
            # Click More Options and wait for menu to appear
            await page.get_by_role("button", name="More Options ").click()
            
            # Wait for export option to be visible and clickable
            export_link = page.get_by_role("link", name="Export Report")
            await export_link.wait_for(state="visible", timeout=10000)
            
            # Ensure the export link is fully loaded and clickable
            await export_link.wait_for(state="attached", timeout=5000)
            
            async with page.expect_download(timeout=30000) as download_info:
                print("Clicking Export Report...")
                await export_link.click()
            
            download = await download_info.value
            await download.save_as(final_path)
            print(f"✅ File downloaded and saved as: {final_path}")
            
            # Verify file is not empty
            if os.path.exists(final_path):
                file_size = os.path.getsize(final_path)
                print(f"📊 Downloaded file size: {file_size} bytes")
                if file_size < 100:  # Very small file might indicate empty/error
                    print("⚠️ Warning: Downloaded file is very small, might be empty or contain errors")
                else:
                    print("✅ File appears to have data")
            else:
                print("❌ Warning: Downloaded file not found")

            print("✅ GF Affiliate P&L extraction completed successfully.")
            return final_path  # Success, exit the retry loop

        except Exception as e:
            print(f"Attempt {attempt} failed: {str(e)}")
            if attempt < max_retries:
                print(f"Retrying in {retry_delay} seconds...")
                await asyncio.sleep(retry_delay)
            else:
                print("All retry attempts failed")
                raise
        finally:
            if context:
                try:
                    await context.close()
                except:
                    pass
            if browser:
                try:
                    await browser.close()
                except:
                    pass



def is_valid_date(date_str1, date_str2):
    try:
        # Try to parse the date string
        parsed_date1 = datetime.strptime(date_str1, "%m/%d/%Y")
        parsed_date2 = datetime.strptime(date_str2, "%m/%d/%Y")
        return True
    except ValueError:
        return False

async def call_Project_2_GF(update, context, current_date):
    chat_id = update.message.chat_id
    group_chat_name = update.message.chat.title if update.message.chat else None
    print(f"🔍 Calling Project 2 KT")
    print(update)
    if group_chat_name not in group_chats_allowed:
        print("❌ Bot not allowed in this chat")
        return
    try:
        await context.bot.send_message(
            chat_id=chat_id,
            text="⏳ Extracting and analysing your data, please wait..."
        )
        async with async_playwright() as playwright:
            await Playwright_Vrio_GF_Project_2_async(playwright, current_date)
        success, output_path, message = run_GF_project_notebook2()
        if success:
            clean_text = output_format_gf2(message)
            await send_long_message(context, chat_id, clean_text)
        else:
            print(f"❌ Notebook execution failed: {output_path}")
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"❌ Failed to process the file: {output_path}"
            )
    except Exception as e:
        error_msg = str(e)
        print(f"❌ Error in call_Project_2_KT: {error_msg}")
        await context.bot.send_message(
            chat_id=chat_id,
            text=f"❌ An error occurred: {error_msg}"
        )
    current_dir = os.getcwd()
    delete_unwanted_files(current_dir, ORIGINAL_FILES)


async def handle_reply_Project_2_GF(update, replied_to_text, context):
    date_range = update.message.text
    chat_id = update.message.chat_id
    current_date = datetime.now()
    
    # Format validation
    if not re.match(r'^\d{2}/\d{2}/\d{4} - \d{2}/\d{2}/\d{4}$', date_range):
        await context.bot.send_message(
            chat_id=chat_id,
            text="❌ Invalid date range format. Please reply again using the format MM/DD/YYYY - MM/DD/YYYY"
        )
        return
    
    # Date validation
    start_date, end_date = date_range.split(" - ")
    if not is_valid_date(start_date, end_date):
        await context.bot.send_message(
            chat_id=chat_id,
            text="❌ Invalid dates provided. Please make sure both dates are valid. Please reply again."
        )
        return
    
    start_dt = datetime.strptime(start_date, "%m/%d/%Y")
    end_dt = datetime.strptime(end_date, "%m/%d/%Y")
    
    # Various validations (future dates, order, 6-month limit)
    if start_dt > end_dt:
        await context.bot.send_message(
            chat_id=chat_id,
            text="❌ Start date must be before end date. Please reply again."
        )
        return
    
    if start_dt > current_date or end_dt > current_date:
        await context.bot.send_message(
            chat_id=chat_id,
            text="❌ Date range cannot be in the future. Please reply again."
        )
        return
    
    six_months_ago = current_date - relativedelta(months=6)
    if start_dt < six_months_ago or end_dt < six_months_ago:
        await context.bot.send_message(
            chat_id=chat_id,
            text="❌ Date range cannot be more than 6 months ago. Please reply again."
        )
        return

    # Success path
    await context.bot.send_message(
        chat_id=chat_id,
        text="✔ Date range is valid, fetching PNL for the selected date range..."
    )
    clean_date_range = date_range.replace("/", "-")
    await call_Project_2_GF(update, context, clean_date_range)


async def handle_all_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """This function will be called for every non-command text message"""
    try:
        chat_id = update.message.chat_id
        message_text = update.message.text or ""
        bot_username = context.bot.username
        
        # Check if bot was mentioned
        if f"@{bot_username}" in message_text:
            # Store the mention time for document processing
            if 'recent_mentions' not in context.chat_data:
                context.chat_data['recent_mentions'] = {}
            context.chat_data['recent_mentions'][chat_id] = datetime.now()
            logger.info(f"🤖 Bot mentioned in chat {chat_id}")
            
        # Check for reply to date range prompt
        if update.message.reply_to_message:
            replied = update.message.reply_to_message
            replied_to_text = replied.text
            if "What date range would you like to consider? (Please reply to this message with the format MM/DD/YYYY - MM/DD/YYYY)" == replied_to_text:
                await handle_reply_Project_2_GF(update, replied_to_text, context)
                return
            
    except Exception as e:
        logger.error(f"Error in handle_all_messages: {e}")

async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle document messages."""
    try:
        logger.info("🔄 Document handler triggered")
        
        # Get basic file info
        file = update.message.document
        file_name = file.file_name
        chat_id = update.message.chat_id
        group_chat_name = update.message.chat.title if update.message.chat else None
        
        logger.info(f"📄 Received document: {file_name}")
        logger.info(f"💬 In chat: {group_chat_name}")
        
        if group_chat_name not in group_chats_allowed:
            logger.warning(f"❌ Bot not allowed in chat: {group_chat_name}")
            return
        
        # Check for bot mention in caption
        caption = update.message.caption or ""
        bot_username = context.bot.username
        caption_mentions_bot = f"@{bot_username}" in caption
        
        # Check if bot was recently mentioned
        was_recently_mentioned = False
        if 'recent_mentions' in context.chat_data and chat_id in context.chat_data['recent_mentions']:
            now = datetime.now()
            mention_time = context.chat_data['recent_mentions'][chat_id]
            was_recently_mentioned = (now - mention_time).total_seconds() < 300  # 5 minutes
        
        logger.info(f"🤖 Bot mention status - Caption: {caption_mentions_bot}, Recent: {was_recently_mentioned}")
        
        # Skip processing if bot wasn't mentioned
        if not (caption_mentions_bot or was_recently_mentioned):
            await update.message.reply_text(f"Please mention me with @{bot_username} before uploading files for processing.")
            logger.warning("❌ Bot not mentioned in caption or recently")
            return

        # Handle GF Project 1 (DEPREC)
        if any(keyword in file_name.lower() for keyword in ["gf", "deprec", "reconciliation"]):
            logger.info("✅ Detected Project 1 file")
            await handle_Project_1_GF(update, context)
            return

        # Handle GF Project 3
        elif "eom" in file_name.lower() and "view" in file_name.lower():
            logger.info("✅ Detected Project 3 file")
            await handle_Project_3_GF(update, context)
            return

        else:
            logger.warning(f"❌ File doesn't match any known project: {file_name}")
            await context.bot.send_message(
                chat_id=chat_id,
                text=f"❌ File doesn't match any known project: {file_name}"
            )
            
    except Exception as e:
        import traceback
        error_msg = f"❌ Error processing file:\n{str(e)}\n\n{traceback.format_exc()}"
        logger.error(error_msg)
        await context.bot.send_message(
            chat_id=chat_id,
            text=error_msg
        )



async def run_project_5_async():
    """Async wrapper for Project A"""
    def run_project_5_sync():
        print("🚀 [Project A] Starting execution...")
        try:
            main_function_Project_5_GF()
            print("✅ [Project A] Completed execution")
        except Exception as e:
            print(f"❌ [Project A] Failed: {e}")
            raise
    
    # Run in thread to avoid blocking
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, run_project_5_sync)

async def run_project_6_async():
    """Async wrapper for Project B"""
    def run_project_6_sync():
        print("🚀 [Project B] Starting execution...")
        try:
            main_function_Project_6_GF()
            print("✅ [Project B] Completed execution")
        except Exception as e:
            print(f"❌ [Project B] Failed: {e}")
            raise
    
    # Run in thread to avoid blocking
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, run_project_6_sync)

async def run_project_8_async():
    """Async wrapper for Project C"""
    def run_project_8_sync():
        print("🚀 [Project C] Starting execution...")
        try:
            # Check if we should run Project 8 based on timing conditions
            if should_run_project_8():
                main_function_Project_8_GF()
                print("✅ [Project C] Completed execution")
            else:
                print("⏭️ [Project C] Skipped due to timing conditions")
        except Exception as e:
            print(f"❌ [Project C] Failed: {e}")
            raise
    
    # Run in thread to avoid blocking
    loop = asyncio.get_event_loop()
    await loop.run_in_executor(None, run_project_8_sync)



def schedule_parallel_execution_GF():
    """Wrapper for asyncio parallel execution"""
    try:
        asyncio.run(run_projects_parallel())
    except Exception as e:
        print(f"❌ Scheduler error (parallel): {e}")
        traceback.print_exc()

async def run_projects_parallel():
    """Run multiple projects in parallel - exact KT implementation pattern"""
    print(f"🚀 Starting parallel execution at {datetime.now().strftime('%H:%M:%S')}")
    
    try:
        # Run all projects concurrently using asyncio.gather
        # return_exceptions=True ensures one failure doesn't stop others
        results = await asyncio.gather(
            run_project_5_async(),
            run_project_6_async(),
            run_project_8_async(),
            return_exceptions=True  # CRITICAL: Don't fail if one project fails
        )
        
        # Check results and report status
        project_names = ["Project A", "Project B", "Project C"]
        for i, result in enumerate(results):
            project_name = project_names[i]
            if isinstance(result, Exception):
                print(f"❌ [{project_name}] Failed with error: {result}")
            else:
                print(f"✅ [{project_name}] Completed successfully")
        
        # Final cleanup after all projects
        print("🧹 Performing final cleanup...")
        # Add your cleanup logic here (e.g., delete temporary files)
        # current_dir = os.getcwd()
        # delete_unwanted_files(current_dir, ORIGINAL_FILES)
        delete_unwanted_files(current_dir, ORIGINAL_FILES)
    except Exception as e:
        print(f"❌ Parallel execution failed: {e}")
        traceback.print_exc()
    
    # Dele th eunwanted files 
    print(f"🏁 Parallel execution completed at {datetime.now().strftime('%H:%M:%S')}")
# --- Main bot setup ---
if __name__ == "__main__":
    # Get configuration from environment variables
    BOT_TOKEN = os.getenv('BOT_TOKEN', '7710441269:AAHeICCZsPup_v_gUl6-fhMgRLVVS2wVYmE')
    if not BOT_TOKEN:
        try:
            with open("config.txt", "r") as f:
                BOT_TOKEN = f.read().strip()
        except FileNotFoundError:
            logger.error("⚠️ No BOT_TOKEN found in environment or config.txt file!")
            exit(1)

    # Configure application
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    logger.info(f"🔐 BOT_TOKEN loaded successfully.")

    # Initialize the parallel scheduler system
    print("🚀 Initializing parallel scheduler system...")
    parallel_scheduler = setup_parallel_scheduler_GF()

    if not parallel_scheduler:
        logger.error("❌ Failed to initialize parallel scheduler")
        exit(1)

    # Print all scheduled jobs for debugging
    print("📋 Scheduled jobs:")
    for job in scheduler.get_jobs():
        print(f"  - {job.id}: {job.func.__name__} - Next run: {job.next_run_time}")

    # Add handlers
    # 2. Command handlers

    # Parallel execution test command
    async def test_parallel_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Command to test parallel execution manually"""
        chat_id = update.message.chat_id
        group_chat_name = update.message.chat.title if update.message.chat else None

        if group_chat_name not in group_chats_allowed:
            await update.message.reply_text("❌ Bot not allowed in this chat")
            return

        await update.message.reply_text("🧪 Starting parallel execution test...")

        try:
            await test_parallel_execution()
            await update.message.reply_text("✅ Parallel execution test completed successfully!")
        except Exception as e:
            await update.message.reply_text(f"❌ Parallel execution test failed: {e}")

    app.add_handler(CommandHandler("testparallel", test_parallel_command))
    app.add_handler(CommandHandler("eomfees", call_Project_3_GF))

    app.add_handler(CommandHandler("exportss", handle_exportss_command))

    # We need to make sure that we are conneting the poll ineractions wiht the code/bot so we have to add this into the main loop
    campaign_conversation = ConversationHandler(
        entry_points=[CallbackQueryHandler(handle_poll_interactions, pattern="^campaign_")],
        states={
            WAITING_FOR_DATE_RANGE: [MessageHandler(filters.TEXT & ~filters.COMMAND,
    handle_date_range_reply)]
        },
        fallbacks=[]
    )
    app.add_handler(campaign_conversation)

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_all_messages))

    # Command handler for Project 2
    app.add_handler(CommandHandler("pubpnl", call_Project_2_GF_reply))
    # 3. Document handler (the main entry point for files)
    app.add_handler(MessageHandler(filters.Document.ALL, handle_document))

    logger.info("🤖 Goldfinger Bot is running... Drop a file with a mention to start processing.")
    app.run_polling()
