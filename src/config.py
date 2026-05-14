from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()  # loads .env file into environment variables

OMDB_API_KEY = os.getenv("OMDB_API_KEY")

# Base paths
BASE_DIR = Path(__file__).resolve().parent.parent

CONFIG_DIR = BASE_DIR / "config"
DATA_DIR = BASE_DIR / "data"

# Files
TITLES_FILE = CONFIG_DIR / "titles.json"
OUTPUT_FILE = DATA_DIR / "imdb_results.json"

# Concurrency
MAX_CONCURRENT_REQUESTS = 5

# Batch delay configuration
BATCH_SIZE = 5
BATCH_DELAY_SECONDS = 500