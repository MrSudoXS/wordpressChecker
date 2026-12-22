import asyncio
import logging
import time
from pathlib import Path

import aiohttp

from .config import Settings
from .logger import setup_logger
from .detectors import detect_wordpress
from .fetcher import fetch_url
from .storage import save_results

logger = logging.getLogger(__name__)


async def process_site(session: aiohttp.ClientSession, url: str, settings: Settings) -> dict:
    started = time.monotonic()

    result = {
        "url": url,
        "status_code": None,
        "load_time_ms": None,
        "is_wordpress": False,
        "wp_version": None,
        "error": None,
    }

    try:
        status, html, duration = await fetch_url(session, url)
        result["status_code"] = status
        result["load_time_ms"] = int(duration * 1000)

        if status and 200 <= status < 500 and html:
            is_wp, version = detect_wordpress(html, {})
            result["is_wordpress"] = is_wp
            if settings.detect_wp_version and is_wp: 
                result["wp_version"] = version

    except Exception as e:
        result["error"] = str(e)
        logger.error(f"Error processing {url}: {e}")  # اضافه کردن لاگ خطا

    finally:
        result["processing_time_ms"] = int((time.monotonic() - started) * 1000)

    return result


async def run():
    settings = Settings()
    setup_logger(settings.log_level)

    input_path = settings.input_path()
    output_path = settings.output_path()

    if not input_path.exists():
        logger.error(f"Input file not found: {input_path}")
        return

    with input_path.open("r", encoding="utf-8") as f:
        urls = [line.strip() for line in f if line.strip()]

    if not urls:
        logger.warning("No URLs found in input file.")
        return

    timeout = aiohttp.ClientTimeout(total=settings.request_timeout_seconds)
    connector = aiohttp.TCPConnector(limit=settings.concurrency, ssl=False)

    sem = asyncio.Semaphore(settings.concurrency)

    async def bounded_process(session, url):
        async with sem:
            return await process_site(session, url, settings)

    logger.info(f"Starting to process {len(urls)} URLs with concurrency limit of {settings.concurrency}...")
    start_time = time.monotonic()

    async with aiohttp.ClientSession(timeout=timeout, connector=connector) as session:
        tasks = [bounded_process(session, url) for url in urls]
        all_results = await asyncio.gather(*tasks)

    wordpress_results = [
        result for result in all_results
        if result.get("is_wordpress", False)
    ]

    results_to_save = wordpress_results

    if not results_to_save:
        logger.warning("No WordPress sites detected or no results to save.")
        return

    save_results(results_to_save, output_path, settings.output_format)
    end_time = time.monotonic()
    logger.info(f"Processed {len(all_results)} URLs in {end_time - start_time:.2f} seconds.")
    logger.info(f"Saved results for {len(results_to_save)} WordPress sites to {output_path}")
