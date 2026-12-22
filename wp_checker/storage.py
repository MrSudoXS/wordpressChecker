from pathlib import Path
import pandas as pd


def save_results(results: list[dict], output_file: Path, output_format: str = "csv") -> None:
    df = pd.DataFrame(results)

    if output_format.lower() == "xlsx" or output_file.suffix.lower() == ".xlsx":
        df.to_excel(output_file, index=False)
    else:
        df.to_csv(output_file, index=False, encoding="utf-8-sig")
