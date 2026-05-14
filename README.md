# Movie/TV Shows Titles Scraper

A Python scraper that leverages the **IMDb Suggestion API** and **OMDb API** to retrieve candidates to titles (movies or tv shows). 

*This scraper was built to assist in the process of finding and organizing the titles from Netflix reports*.

## Features

- **Asynchronous Processing**: Built with `asyncio` and `httpx` for fast, non-blocking network requests.
- **Dual API Integration**:
  - **IMDb Suggestion API**: Fetches real-time search suggestions, IMDb IDs, and rankings.
  - **OMDb API**: Retrieves detailed metadata (Title, Year, Poster, Type, etc.).
- **Smart Concurrency**: Uses semaphores to manage concurrent requests and prevent rate limiting.
- **Incremental Scraping**: Automatically detects existing results and only processes new titles.
- **Batch Support**: Configurable batch sizes and delays to ensure stability over large datasets.
- **Robust Parsing**: Handles titles with multiple names or translations (e.g., " Title // Native Title", which is the format Netflix provides its titles in its 6-month reports).

## APIs docummentation

- **IMDb Suggestion API**: We can find related information to this API in the following site pages:
    * https://ryanjennings.ie/imdb/api/python/2020/06/11/imdb-api.html

- **OMDb API**: Even though it seems not having major updates in several years (last logged updated is from 2019), it is still possible to get a free API key and retrieve data. More information can be found directly in their website:
    * https://www.omdbapi.com/

## Tech Stack

- **Python 3.8+**
- **[httpx](https://www.python-httpx.org/)**: Next-generation HTTP client.
- **[python-dotenv](https://saurabh-kumar.com/python-dotenv/)**: For secure environment variable management.
- **AsyncIO**: For concurrent execution.

## Prerequisites

- **Python 3.8 or higher**
- **OMDb API Key**: You can get a free or paid key at [omdbapi.com](http://www.omdbapi.com/apikey.aspx).

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/data_movies_scraper.git
   cd data_movies_scraper
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install httpx python-dotenv
   ```

4. **Configure Environment Variables**:
   Create a `.env` file in the root directory:
   ```env
   OMDB_API_KEY=your_api_key_here
   ```

## Usage

### 1. Prepare Input Data
Place your movie/TV show titles in `config/titles.json` as a JSON array:
```json
[
  "Breaking Bad",
  "The Matrix",
  "Interstellar // 인터스텔라"
]
```

### 2. Run the Scraper
```bash
python src/main.py
```

### 3. View Results
Results are saved incrementally in `data/imdb_results.json`.

## Configuration

You can tune the scraper performance in `src/config.py`:

- `MAX_CONCURRENT_REQUESTS`: Number of simultaneous API calls (default: 5).
- `BATCH_SIZE`: Number of items per processing cycle (default: 5).
- `BATCH_DELAY_SECONDS`: Delay between batches to respect API limits (default: 500s).

## Project Structure

```text
data_movies_scraper/
├── config/             # Input titles and configuration
├── data/               # Scraped results (generated)
├── src/                
│   ├── config.py       # Path and API configuration
│   ├── main.py         # Entry point and orchestration
│   └── scraper.py      # Fetching logic for IMDb/OMDb
├── .env                # API Keys (gitignored)
├── .gitignore          # Git exclusion rules
└── README.md           # This file
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.

---
*Disclaimer: This tool is for educational purposes. Please respect the Terms of Service of IMDb and OMDb when using their APIs.*
