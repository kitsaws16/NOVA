from ollama import chat
import json
from urllib.parse import urlparse

def get_domain(url):
    domain = urlparse(url).netloc.lower()
    #Remove "www." at the start of a url
    if domain.startswith("www."):
        domain = domain[4:]

    return domain

def domain_score(name, url):
    name = name.lower().strip()
    domain = get_domain(url)

    #Remove .com, .org, etc.
    domain_name = domain.split(".")[0]

    #Remove spaces from the requested name
    clean_name = name.replace(" ", "")

    #Exact match
    if domain_name == clean_name:
        return 2

    #Check individual words
    name_words = name.split()

    for word in name_words:
        if word == domain_name:
            return 1

    return 0

def check_domain(name, url):
    #Clean the requested name
    name = name.lower().strip()

    #Clean the requested website name
    domain = urlparse(url).netloc.lower()

    #Extract the domain from the URL
    domain = domain.replace("www.", "")

    #Split the domain into parts
    domain_parts = domain.split(".")

    name_words = name.split()
    #Count how many words from the requested name appear in the domain
    matches = 0

    for word in name_words:
        if word in domain_parts:
            matches += 1

    if matches == len(name_words):
        return 2

    elif matches > 0:
        return 1

    else:
        return 0



def choose_website(name, results):

    formatted_results = ""

    for i, result in enumerate(results):
        formatted_results += (
            f"Result {i + 1}:\n"
            f"Title: {result['title']}\n"
            f"URL: {result['url']}\n"
            f"Description: {result.get('content', '')}\n\n"

        )

    response = chat(
        model="qwen3:1.7b",
        think=False,
        messages=[
            {
                "role": "system",
                "content": """
You are Verity's Website Finder AI.

Your job is to choose the search result that is MOST LIKELY
to be the official website the user intended.

Do not explain your decision.

Return ONLY a JSON object in this format:

{
    "url": "the selected URL",
    "confidence": 0.0
}

Rules:
- Prefer the official website of the requested organization or service.
- Do not choose unrelated websites just because their name is similar.
- Prefer the main homepage over contact pages, about pages, or other subpages.
- If no result appears relevant, return:
{
    "url": null,
    "confidence": 0.0
}
"""
            },
            {
                "role": "user",
                "content": (
                    f"User wants the website for: {name}\n\n"
                    f"Search results:\n{formatted_results}"
                )
            }
        ]

    )

    return response["message"]["content"]


if __name__ == "__main__":
    tests = [
        ("instagram", "https://instagram.com"),
        ("instagram", "https://x.com/instagram"),
        ("google drive", "https://drive.google.com"),
        ("youtube music", "https://music.youtube.com"),
        ("discord", "https://discord.com"),
    ]

    for name, url in tests:
        print(name, "->", domain_score(name, url))