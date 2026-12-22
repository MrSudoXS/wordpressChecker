import re


def detect_wordpress(html: str, headers: dict | None = None) -> tuple[bool, str | None]:
    """
detect wp by html tags
    """
    text = html.lower() if html else ""

    clues = [
        "wp-content",
        "wp-includes",
        "wordpress",
        "content=\"wordpress",
        "wp-json",
        "wp-emoji-release.min.js",
    ]

    is_wp = any(clue in text for clue in clues)

    version = None
    if is_wp:
        m = re.search(r'generator["\']\s*content=["\']wordpress\s*([\d.]+)', text)
        if not m:
            m = re.search(r'wordpress\s*([\d.]+)', text)
        if m:
            version = m.group(1)

    return is_wp, version
