import webbrowser
from urllib.parse import quote


def search_google(target):
    query = target

    search_url = "https://www.google.com/search?q=" + quote(query)

    print("Verity: Searching for", query)
    webbrowser.open(search_url)



