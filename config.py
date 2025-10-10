import os

# Database
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///news_aggregator.db')

# RSS Feeds
RSS_FEEDS = {
    "The New York Times": "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml",
    "BBC News": "http://feeds.bbci.co.uk/news/rss.xml",
    "CNN": "http://rss.cnn.com/rss/cnn_topstories.rss",
    "The Guardian": "https://www.theguardian.com/world/rss",
    "TechCrunch": "https://techcrunch.com/feed/",
    "Fox News": "https://moxie.foxnews.com/google-publisher/world.xml",
    "MSNBC": "https://www.msnbc.com/feed",
    "Al Jazeera": "https://www.aljazeera.com/xml/rss/all.xml",
    "Washington Post": "https://feeds.washingtonpost.com/rss/world",
    "ABC News": "https://abcnews.go.com/abcnews/topstories",
    "CBS News": "https://www.cbsnews.com/latest/rss/main",
    "NBC News": "https://feeds.nbcnews.com/nbcnews/public/news",
    "NPR": "https://feeds.npr.org/1001/rss.xml",
    "HuffPost": "https://www.huffpost.com/section/front-page/feed",
    "Politico": "https://rss.politico.com/politics-news.xml",
    "DW": "https://rss.dw.com/xml/rss-en-all",
    "France 24": "https://www.france24.com/en/rss",
    "The Hill": "https://thehill.com/rss/syndicator/19110",
    "Vox": "https://www.vox.com/rss/index.xml",
    "Sky News": "https://feeds.skynews.com/feeds/rss/world.xml"
}

# AI Models
SUMMARIZATION_MODEL = "sshleifer/distilbart-cnn-12-6"
CATEGORIZATION_MODEL = "facebook/bart-large-mnli"
CATEGORIES = ["Politics", "Sports", "Business", "Technology", "Entertainment", "Health", "Science", "World News"]

# Other settings
UPDATE_FREQUENCY = 30  # seconds, for real-time fetching
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
MODEL_CACHE_SIZE = 10

# Disabled feeds due to access issues
DISABLED_FEEDS = [
    "France 24",  # 403 Forbidden
    "Vox",        # 420 X-Forbidden
    "The Hill"    # 429 Too Many Requests
]
