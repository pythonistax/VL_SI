import asyncio
import subprocess
import sys
import time
import logging
from pathlib import Path
from datetime import datetime

# Set UTF-8 encoding for Windows console (must be done BEFORE logging setup)
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('agent_serv_si.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Layer 5: Main synchronous functions
def run_bank_statement_sync():
    """Run bank statement processor as subprocess with real-time output"""
    logger.info("="*80)
    logger.info("STARTING: bank_statement_retriever_and_organizer.py")
    logger.info("="*80)

    try:
        process = subprocess.Popen(
            [sys.executable, "bank_statement_retriever_and_organizer.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding='utf-8',
            errors='replace',
            cwd=Path.cwd(),
            bufsize=1,
            universal_newlines=True
        )

        # Stream output in real-time
        for line in process.stdout:
            print(line, end='')

        process.wait()
        returncode = process.returncode

        if returncode == 0:
            logger.info("✓ COMPLETED: bank_statement_retriever_and_organizer.py")
        else:
            logger.error(f"✗ ERROR in bank_statement_retriever_and_organizer.py")
            logger.error(f"Return code: {returncode}")

        return returncode

    except Exception as e:
        logger.error(f"✗ EXCEPTION in bank_statement_retriever_and_organizer.py: {e}")
        return -1


def run_playwright_sync():
    """Run Playwright script as subprocess with real-time output"""
    logger.info("="*80)
    logger.info("STARTING: SI_DEPREC_playwright.py")
    logger.info("="*80)

    try:
        process = subprocess.Popen(
            [sys.executable, "SI_DEPREC_playwright.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding='utf-8',
            errors='replace',
            cwd=Path.cwd(),
            bufsize=1,
            universal_newlines=True
        )

        # Stream output in real-time
        for line in process.stdout:
            print(line, end='')

        process.wait()
        returncode = process.returncode

        if returncode == 0:
            logger.info("✓ COMPLETED: SI_DEPREC_playwright.py")
        else:
            logger.error(f"✗ ERROR in SI_DEPREC_playwright.py")
            logger.error(f"Return code: {returncode}")

        return returncode

    except Exception as e:
        logger.error(f"✗ EXCEPTION in SI_DEPREC_playwright.py: {e}")
        return -1


def run_crm_integrator_sync():
    """Run CRM report integrator as subprocess with real-time output"""
    logger.info("="*80)
    logger.info("STARTING: CRM_report_integrator_with_bank_statements.py")
    logger.info("="*80)

    try:
        process = subprocess.Popen(
            [sys.executable, "CRM_report_integrator_with_bank_statements.py"],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding='utf-8',
            errors='replace',
            cwd=Path.cwd(),
            bufsize=1,
            universal_newlines=True
        )

        # Stream output in real-time
        for line in process.stdout:
            print(line, end='')

        process.wait()
        returncode = process.returncode

        if returncode == 0:
            logger.info("✓ COMPLETED: CRM_report_integrator_with_bank_statements.py")
        else:
            logger.error(f"✗ ERROR in CRM_report_integrator_with_bank_statements.py")
            logger.error(f"Return code: {returncode}")

        return returncode

    except Exception as e:
        logger.error(f"✗ EXCEPTION in CRM_report_integrator_with_bank_statements.py: {e}")
        return -1


# Layer 4: Async wrappers
async def run_bank_statement_async():
    """Async wrapper for bank statement processor"""
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, run_bank_statement_sync)


async def run_playwright_async():
    """Async wrapper with file polling for Playwright script"""
    # Wait for date metadata pickle to appear
    data_dir = Path.cwd()
    pickle_path = data_dir / 'deprec_date_metadata.pkl'

    logger.info("Waiting for deprec_date_metadata.pkl to appear...")
    start_time = time.time()

    while not pickle_path.exists():
        await asyncio.sleep(0.5)  # Check every 500ms
        elapsed = time.time() - start_time
        if elapsed > 300:  # 5 minute timeout
            logger.error("✗ TIMEOUT: deprec_date_metadata.pkl did not appear within 5 minutes")
            return -1

    logger.info(f"✓ Found deprec_date_metadata.pkl after {time.time() - start_time:.1f}s")

    # Run Playwright script
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, run_playwright_sync)


# Layer 3: Parallel orchestrator
async def run_parallel_scripts():
    """Run bank statement and Playwright scripts in parallel"""
    logger.info("\n" + "="*80)
    logger.info("PHASE 1: PARALLEL EXECUTION")
    logger.info("="*80)

    results = await asyncio.gather(
        run_bank_statement_async(),
        run_playwright_async(),
        return_exceptions=True
    )

    logger.info("\n" + "="*80)
    logger.info("PHASE 1 COMPLETE")
    logger.info(f"Bank Statement Result: {results[0]}")
    logger.info(f"Playwright Result: {results[1]}")
    logger.info("="*80 + "\n")

    return results


# Main execution
def main():
    """Main entry point"""
    start_time = datetime.now()
    logger.info("\n" + "="*80)
    logger.info("SMARTIMPACT DEPREC AGENT SERVICE")
    logger.info(f"Started: {start_time.strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("="*80 + "\n")

    try:
        # Phase 1: Run bank statement and Playwright in parallel
        parallel_results = asyncio.run(run_parallel_scripts())

        # Phase 2: Run CRM integrator after both complete
        logger.info("="*80)
        logger.info("PHASE 2: CRM INTEGRATION")
        logger.info("="*80)

        crm_result = run_crm_integrator_sync()

        # Summary
        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()

        logger.info("\n" + "="*80)
        logger.info("EXECUTION SUMMARY")
        logger.info("="*80)
        logger.info(f"Total Duration: {duration:.1f}s")
        logger.info(f"Bank Statement: {'✓ Success' if parallel_results[0] == 0 else '✗ Failed'}")
        logger.info(f"Playwright: {'✓ Success' if parallel_results[1] == 0 else '✗ Failed'}")
        logger.info(f"CRM Integrator: {'✓ Success' if crm_result == 0 else '✗ Failed'}")
        logger.info("="*80 + "\n")

    except Exception as e:
        logger.error(f"✗ CRITICAL ERROR in main execution: {e}")
        raise


if __name__ == "__main__":
    main()
