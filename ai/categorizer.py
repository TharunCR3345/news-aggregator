from transformers import pipeline
from core.logger import logger
from config import CATEGORIZATION_MODEL, CATEGORIES

class Categorizer:
    def __init__(self):
        try:
            self.classifier = pipeline("zero-shot-classification", model=CATEGORIZATION_MODEL)
            logger.info("Categorizer model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load categorizer model: {e}")
            self.classifier = None

    def categorize(self, text):
        if not self.classifier:
            return self.fallback_categorize(text)
        if not text or len(text.strip()) == 0:
            return "Uncategorized"
        try:
            result = self.classifier(text, CATEGORIES)
            return result['labels'][0]  # Highest score
        except Exception as e:
            logger.error(f"Error categorizing text: {e}")
            return self.fallback_categorize(text)

    def fallback_categorize(self, text):
        # Keyword-based fallback
        text_lower = text.lower()
        if 'politics' in text_lower or 'government' in text_lower:
            return "Politics"
        elif 'sports' in text_lower or 'game' in text_lower:
            return "Sports"
        elif 'business' in text_lower or 'economy' in text_lower:
            return "Business"
        elif 'technology' in text_lower or 'tech' in text_lower:
            return "Technology"
        elif 'entertainment' in text_lower or 'movie' in text_lower:
            return "Entertainment"
        elif 'health' in text_lower or 'medical' in text_lower:
            return "Health"
        elif 'science' in text_lower:
            return "Science"
        else:
            return "World News"
