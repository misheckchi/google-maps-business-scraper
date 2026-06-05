# Google Maps Business Scraper

A lightweight Python utility to export Google Places search results to CSV using the official Google Places API.

## What it does
- Runs a Places Text Search query
- Retrieves business details for each result
- Saves structured output to a CSV file
- Supports query biasing using location and radius

## Requirements
- Python 3.8 or newer
- Google Cloud project with the Places API enabled
- A valid Google API key with Places API access

## Setup
1. Copy `.env.example` to `.env`
2. Open `.env` and set `GOOGLE_API_KEY`
3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

```bash
python scraper.py --query "coffee shops in Seattle" --max-results 200 --output results.csv
```

### Example

```bash
python scraper.py --query "coffee shops in Blantyre" --max-results 100 --output blantyre_coffee.csv
```

### Optional Windows launcher

Use `run_scraper.bat` to run the script on Windows with configurable settings.

## Command line options
- `--query` (required): Search query text
- `--api-key`: Overrides `GOOGLE_API_KEY` from `.env`
- `--location`: `lat,lng` to bias results
- `--radius`: Radius in meters for location bias
- `--max-results`: Maximum number of places to fetch
- `--output`: CSV output file path

## Configuration
Create a `.env` file with the following content:

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

## Notes
- This project uses the official Google Places API; avoid HTML scraping of Google Maps.
- Keep your API key secret and do not commit `.env`.
- The free Places API quota may be limited; monitor usage in the Google Cloud Console.

## Included files
- `scraper.py` — main export script
- `requirements.txt` — Python dependency list
- `.env.example` — sample environment configuration
- `.gitignore` — ignored files for Git
- `run_scraper.bat` — optional Windows launcher
- `CONTRIBUTING.md` — contribution guidelines
- `LICENSE` — project license

## Contributing
Contributions are welcome. See `CONTRIBUTING.md` for details on how to propose changes, report issues, and improve the repository.
