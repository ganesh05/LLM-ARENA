import requests
from bs4 import BeautifulSoup

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3',
    'Accept-Language': 'en-US,en;q=0.9',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8'
}

def scrape_website(url):
    if not url.startswith("http", "https"):
        url = "https://" + url  # Ensure the URL starts with http or https
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)  # Set a timeout for the request
        response.raise_for_status()  # Raise an error for bad responses
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")

    soup = BeautifulSoup(response.content, 'html.parser')
    title = soup.title.string if soup.title else 'No title found'

    for tag in soup.find_all(["script", "style", "nav", "footer", "header", "img", "input"]):
        tag.decompose()  # Remove unwanted tags

    text = soup.get_text(separator=' ', strip=True)
    return title, text