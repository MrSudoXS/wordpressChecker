# WordPress Checker

A Python tool that detects whether websites are powered by WordPress or other technologies and exports the results to a CSV file.

## Features

- WordPress and non-WordPress detection.
- Bulk website checking.
- Configurable concurrency.
- Request timeout configuration.
- Resume support for interrupted scans.
- WordPress version detection.
- CSV result export.
- Configurable logging.

## Project Structure

```text
WordPress-Checker/
├── main.py
├── sites.txt
├── config.example.env
├── .env
├── requirements.txt
├── results.csv
└── README.md
```

## Configuration

The project uses environment variables for configuration.

Create a `.env` file based on `config.example.env`:

```env
INPUT_FILE=sites.txt
OUTPUT_FILE=results.csv
OUTPUT_FORMAT=csv
CONCURRENCY=20
REQUEST_TIMEOUT_SECONDS=20
LOG_LEVEL=INFO
RESUME=true
DETECT_WP_VERSION=true
```

### Configuration Options

| Variable | Description | Default |
|---|---|---|
| `INPUT_FILE` | Input file containing website URLs | `sites.txt` |
| `OUTPUT_FILE` | Output results file | `results.csv` |
| `OUTPUT_FORMAT` | Export format | `csv` |
| `CONCURRENCY` | Number of concurrent requests | `20` |
| `REQUEST_TIMEOUT_SECONDS` | Request timeout in seconds | `20` |
| `LOG_LEVEL` | Logging level | `INFO` |
| `RESUME` | Resume interrupted scans | `true` |
| `DETECT_WP_VERSION` | Enable WordPress version detection | `true` |

## Installation

Clone the repository:

```bash
git clone https://github.com/MrSudoXS/wordpressChecker.git
cd wordpressChecker
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Input

Add website URLs to `sites.txt`, one URL per line:

```text
https://example.com
https://example.org
https://example.net
```

## Usage

Run the checker:

```bash
python main.py
```

The program reads websites from `sites.txt`, checks them, and exports the results to `results.csv`.

## Output

Example CSV results:

```csv
website,status,wordpress_version
https://example.com,WordPress,6.x
https://example.org,Non-WordPress,
```

## Notes

- An active internet connection is required.
- Detection relies on publicly accessible website information.
- Some websites may hide their CMS information.
- Keep your local `.env` file out of version control.

## License

MIT
