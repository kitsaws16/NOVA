import json
from web_search import search_website

def load_websites():
    with open ("websites.json", "r",) as file:
        return json.load(file)

def save_website(name, url):
    websites = load_websites()

    websites[name] = {
        "url": url
    }

    with open("websites.json", "w") as file:
        json.dump(websites, file, indent=4)

def get_website(name):
    websites = load_websites()

    if name in websites:
        return websites[name]["url"]


    return None


def find_website(name):

    url = get_website(name)

    if url:
        print("Verity: I found it in my saved websites!")
        return url

    print("Verity: I don't know that website yet.")
    print("Verity: Searching the web...")

    result = search_website(name)

    if result is None:
        print("Verity: I couldn't find that website")
        return None

    url = result["url"]

    save_website(name, url)

    print("Verity: I found", url)
    print("Verity: I'll remember it next time.")

    return url


