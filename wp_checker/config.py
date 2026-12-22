from dataclasses import dataclass
from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    input_file: str = os.getenv("INPUT_FILE", "sites.txt")
    output_file: str = os.getenv("OUTPUT_FILE", "results.csv")
    output_format: str = os.getenv("OUTPUT_FORMAT", "csv")  # csv or xlsx
    concurrency: int = int(os.getenv("CONCURRENCY", "20"))
    request_timeout_seconds: int = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "20"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    resume: bool = os.getenv("RESUME", "true").lower() in ("1", "true", "yes", "y")
    detect_wp_version: bool = os.getenv("DETECT_WP_VERSION", "true").lower() in ("1", "true", "yes", "y")

    def input_path(self) -> Path:
        return Path(self.input_file)

    def output_path(self) -> Path:
        return Path(self.output_file)
