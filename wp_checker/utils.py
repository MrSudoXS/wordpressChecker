import re

def normalize_domain(line: str) -> str | None:
    s = line.strip()
    if not s:
        return None
    s = re.sub(r"^https?://", "", s, flags=re.IGNORECASE)
    s = s.rstrip("/")
    return s or None

def make_url(domain: str, scheme: str) -> str:
    return f"{scheme}://{domain}"
