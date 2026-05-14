import json
import asyncio
import httpx

from config import (
    TITLES_FILE,
    OUTPUT_FILE,
    DATA_DIR,
    MAX_CONCURRENT_REQUESTS,
    BATCH_SIZE,
    BATCH_DELAY_SECONDS,
    OMDB_API_KEY
)

from scraper import fetch_imdb_suggestions, fetch_omdb


def load_titles():
    with open(TITLES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def load_existing_results():
    """
    Load previous scraper results if they exist.
    """

    if not OUTPUT_FILE.exists():
        return []

    with open(OUTPUT_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_results(results):
    DATA_DIR.mkdir(exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)


def chunked(items, size):
    for i in range(0, len(items), size):
        yield items[i:i + size]

def get_processed_titles(existing_results):
    """
    Build a set of already processed titles.
    """

    processed = set()

    for item in existing_results:

        query = item.get("query")

        if query:
            processed.add(query)

    return processed

async def process_title(client, semaphore, title: str):
    sent_title = title
    if "//" in title:
        sent_title = title.split('//')[0].strip()
        
    async with semaphore:

        imdb_task = fetch_imdb_suggestions(client, sent_title)
        omdb_task = fetch_omdb(client, sent_title, OMDB_API_KEY)

        imdb_results, omdb_result = await asyncio.gather(
            imdb_task,
            omdb_task
        )

        return {
            "query": title,
            "imdb": imdb_results,
            "omdb": omdb_result
        }

async def run():

    titles = load_titles()
    
    existing_results = load_existing_results()

    processed_titles = get_processed_titles(existing_results)
    
    # Skip already processed titles
    pending_titles = [
        title
        for title in titles
        if title not in processed_titles
    ]

    skipped_count = len(titles) - len(pending_titles)

    print(f"Loaded {len(titles)} titles")
    print(f"Skipping {skipped_count} already processed titles")
    print(f"Pending titles: {len(pending_titles)}")

    if not pending_titles:
        print("Nothing new to scrape.")
        return

    semaphore = asyncio.Semaphore(MAX_CONCURRENT_REQUESTS)

    all_results = existing_results.copy()

    async with httpx.AsyncClient(timeout=30) as client:

        batches = list(chunked(titles, BATCH_SIZE))

        for i, batch in enumerate(batches, start=1):

            print(f"Batch {i}/{len(batches)}")

            tasks = [
                process_title(client, semaphore, title)
                for title in batch
            ]

            results = await asyncio.gather(*tasks)

            all_results.extend(results)

            save_results(all_results)

            if i < len(batches):
                await asyncio.sleep(BATCH_DELAY_SECONDS)

    print(f"Done: {len(all_results)} items saved")

if __name__ == "__main__":
    asyncio.run(run())