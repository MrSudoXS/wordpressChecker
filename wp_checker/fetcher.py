import time
import aiohttp


async def fetch_url(session: aiohttp.ClientSession, url: str) -> tuple[int | None, str, float]:
    """
    fetching urls
    """
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    start = time.monotonic()

    try:
        async with session.get(url, allow_redirects=True) as response:
            text = await response.text(errors="ignore")
            duration = time.monotonic() - start
            return response.status, text, duration
    except Exception:
        duration = time.monotonic() - start
        return None, "", duration