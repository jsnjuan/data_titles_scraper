import httpx


# ---------------------------
# IMDb Suggestion API
# ---------------------------

async def fetch_imdb_suggestions(client, title: str):

    query = title.strip().replace(" ", "%20")
    url = f"https://v3.sg.media-imdb.com/suggestion/t/{query}.json"

    try:
        r = await client.get(url)

        if r.status_code != 200:
            return []

        data = r.json()

        results = []

        for i, item in enumerate(data.get("d", [])):

            imdb_id = item.get("id")
            name = item.get("l")

            if not imdb_id or not name:
                continue

            results.append({
                "search_rank": i,
                "imdb_id": imdb_id,
                "title": name,
                "year": item.get("y"),
                "type": item.get("q"),
                "type_id": item.get("qid"),
                "rank": item.get("rank"), 
                "s": item.get("s"), 
                "source": "imdb_suggestion"
            })

        return results

    except Exception:
        return []


# ---------------------------
# OMDb API
# ---------------------------

async def fetch_omdb(client, title: str, api_key: str):

    if not api_key:
        return {"error": "Missing OMDb API key"}

    url = "http://www.omdbapi.com/"

    params = {
        "s": title,
        "apikey": api_key
    }
    try:
        r = await client.get(url, params=params)

        if r.status_code != 200:
            return {"error": f"HTTP {r.status_code}"}

        data = r.json()

        if data.get("Response") == "False":
            return {"error": data.get("Error")}

        results = []
        
        total_results =data.get("totalResults")
        
        for i, item in enumerate(data.get("Search", [])):
        
            results.append({
                "search_rank": i,
                "title": item.get("Title"),
                "year": item.get("Year"),
                "imdb_id": item.get("imdbID"),
                "type": item.get("Type"), 
                "poster_url": item.get("Poster"), 
                "total_results": total_results,
                "source": "omdb_search"
            })

        return results

    except Exception as e:
        return {"error": str(e)}