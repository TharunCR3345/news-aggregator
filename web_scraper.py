himport requests
from bs4 import BeautifulSoup
from logger import logger
from config import RSS_FEEDS  # Use keys for sources
from status import update_status

def scrape_website(url, source, selectors):
    """
    Scrape a single website using provided selectors.
    Returns list of article dicts.
    """
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        
        articles = []
        for item in soup.select(selectors['articles']):
            title_elem = item.select_one(selectors['title'])
            link_elem = item.select_one(selectors['link'])
            date_elem = item.select_one(selectors['date'])
            author_elem = item.select_one(selectors['author'])
            
            title = title_elem.get_text(strip=True) if title_elem else ''
            link = link_elem['href'] if link_elem else ''
            if link and not link.startswith('http'):
                link = 'https://' + source.lower().replace(' ', '') + link
            date = date_elem.get_text(strip=True) if date_elem else ''
            author = author_elem.get_text(strip=True) if author_elem else ''
            
            if title and link:
                articles.append({
                    'title': title,
                    'url': link,
                    'source': source,
                    'date': date,
                    'author': author,
                    'body': ''  # Body fetched later if needed
                })
        update_status(f"Scraped {len(articles)} articles from {source}")
        return articles[:10]  # Limit to top 10 to avoid overload
    except Exception as e:
        logger.warning(f"Error scraping {source}: {e}")
        return []

# Define selectors for key websites (focus on top 5 for performance)
SCRAPERS = {}

def get_scraped_articles():
    all_articles = []
    for source, config in SCRAPERS.items():
        articles = scrape_website(config['url'], source, config['selectors'])
        all_articles.extend(articles)
    return all_articles
