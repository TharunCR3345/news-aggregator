import feedparser
import requests
import time
from datetime import datetime, timedelta
from logger import logger
from config import RSS_FEEDS, DISABLED_FEEDS

def fetch_rss_feed(feed_url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = requests.get(feed_url, headers=headers, timeout=20)
            response.raise_for_status()
            content = response.content
            feed = feedparser.parse(content)
            if feed.bozo:
                logger.warning(f"Error parsing feed {feed_url}: {feed.bozo_exception}")
                return []
            return feed.entries
        except requests.exceptions.HTTPError as e:
            status_code = response.status_code if 'response' in locals() else None
            if status_code in [403, 420]:
                logger.warning(f"Access forbidden for {feed_url} (status {status_code}), skipping: {e}")
                return []
            elif status_code == 429:
                if attempt < max_retries - 1:
                    wait_time = 60  # longer backoff for rate limit
                    logger.warning(f"Rate limited for {feed_url}, retrying in {wait_time}s: {e}")
                    time.sleep(wait_time)
                else:
                    logger.error(f"Failed to fetch RSS feed {feed_url} after {max_retries} attempts due to rate limit: {e}")
                    return []
            else:
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt
                    logger.warning(f"HTTP error for {feed_url}, retrying in {wait_time}s: {e}")
                    time.sleep(wait_time)
                else:
                    logger.error(f"Failed to fetch RSS feed {feed_url} after {max_retries} attempts: {e}")
                    return []
        except requests.exceptions.RequestException as e:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                logger.warning(f"Failed to fetch {feed_url}, retrying in {wait_time}s: {e}")
                time.sleep(wait_time)
            else:
                logger.error(f"Failed to fetch RSS feed {feed_url} after {max_retries} attempts: {e}")
                return []
        except Exception as e:
            logger.error(f"Error parsing feed {feed_url}: {e}")
            return []

def parse_entry(entry, source):
    try:
        image_url = ''
        if hasattr(entry, 'media_content') and entry.media_content:
            image_url = entry.media_content[0]['url']
        elif hasattr(entry, 'enclosures') and entry.enclosures:
            image_url = entry.enclosures[0]['href']

        article_date = datetime(*entry.published_parsed[:6]) if hasattr(entry, 'published_parsed') else datetime.now()

        # Filter out articles older than 1 day
        if article_date < datetime.now() - timedelta(days=1):
            return None

        article = {
            'source': source,
            'url': entry.link,
            'title': entry.title,
            'date': article_date,
            'author': entry.author if hasattr(entry, 'author') else '',
            'body': entry.summary if hasattr(entry, 'summary') else '',
            'image_url': image_url,
        }
        return article
    except Exception as e:
        logger.error(f"Error parsing entry: {e}")
        return None

def get_all_articles():
    articles = []
    for source, url in RSS_FEEDS.items():
        if source in DISABLED_FEEDS:
            logger.info(f"Skipping disabled feed: {source}")
            continue
        logger.info(f"Fetching RSS feed for {source}")
        entries = fetch_rss_feed(url)
        logger.info(f"Skipping first 2 featured articles from {source}")
        for entry in entries[2:]:
            article = parse_entry(entry, source)
            if article:
                articles.append(article)
    return articles
