import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin

def crawl(url : str) ->list[str]:
    session = requests.session()

    response = session.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15)
    response.raise_for_status()

    page_url = url

    soup = BeautifulSoup(response.text, "html.parser")
    links = []

    for item in soup.select("a[href]"):
        href = item.get("href")
        if not href:
            continue

        link = urljoin(page_url, href)
        parsed = urlparse(link)

        if parsed.hostname == "www.autovit.ro" and parsed.path.startswith("/autoturisme/anunt"):
            links.append(link)

    return links

def crawl_pages() -> list[str]:
    STARTING_URL = "https://www.autovit.ro/autoturisme"
    FILTER = "&search%5Border%5D=created_at_first%3Adesc"
    
    all_links = set()

    page_number = 1

    while True:
        url = f"{STARTING_URL}?page={page_number}{FILTER}"
        print(f"Crawling page number #{page_number}")

        links = crawl(url)

        if not links:
            print("No listings found")
            break

        all_links.update(links)

        page_number += 1

    print(f"Found {len(all_links)} links")
    return sorted(all_links)
            

    

        