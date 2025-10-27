from scrapers.rss_parser import get_all_articles
from ai.summarizer import Summarizer
from ai.categorizer import Categorizer
from models import Session, Article
from logger import logger
from flask_socketio import emit

def run_pipeline():
    logger.info("Starting pipeline run")
    articles = get_all_articles()
    logger.info(f"Fetched {len(articles)} articles")

    summarizer = Summarizer()
    categorizer = Categorizer()

    session = Session()
    new_articles_count = 0

    for art in articles:
        # Check if article already exists
        existing = session.query(Article).filter_by(url=art['url']).first()
        if existing:
            continue

        # Summarize
        summary = summarizer.summarize(art['body'])

        # Categorize
        text_for_cat = art['title'] + ' ' + art['body']
        category = categorizer.categorize(text_for_cat)

        # Create new article
        new_article = Article(
            title=art['title'],
            summary=summary,
            source=art['source'],
            category=category,
            date=art['date'],
            url=art['url'],
            image_url=art['image_url']
        )
        session.add(new_article)
        new_articles_count += 1

    session.commit()
    session.close()
    logger.info(f"Pipeline run complete. Added {new_articles_count} new articles")

    # Emit new articles event via WebSocket if there are new articles
    if new_articles_count > 0:
        emit('new_articles', {'count': new_articles_count}, broadcast=True, namespace='/')
