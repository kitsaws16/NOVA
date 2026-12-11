import requests
import json
from ai_website import choose_website, domain_score


API_KEY = "sr_ecbc4717eebe5ce634e731a485a5f548d757f41c6b97d788"



def search_website(name):

    response = requests.post(
        "https://search-router.com/api/search",
        headers={
            "X-API-Key": API_KEY,
            "Content-Type": "application/json"
        },
        json={
            "query": name + " official website",
            "num_results": 10
        },
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    print("Credits remaining:", data.get("credits_remaining"))
    
    results = data.get("results", [])

    if not results:
        return None

    print("\nSEARCH RESULTS:")

    for result in results:
        print(result["url"])

    ai_result = choose_website(name, results)

    ai_result = json.loads(ai_result)

    return ai_result