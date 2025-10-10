from transformers import pipeline
from core.logger import logger
from config import SUMMARIZATION_MODEL

class Summarizer:
    def __init__(self):
        try:
            self.summarizer = pipeline("summarization", model=SUMMARIZATION_MODEL)
            logger.info("Summarizer model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load summarizer model: {e}")
            self.summarizer = None

    def summarize(self, text, max_length=150):
        if not self.summarizer:
            return self.fallback_summarize(text)
        if not text or len(text.strip()) == 0:
            return ""
        try:
            # Truncate text if too long
            if len(text) > 1024:
                text = text[:1024]
            summary = self.summarizer(text, max_length=max_length, min_length=30, do_sample=False)
            return summary[0]['summary_text']
        except Exception as e:
            logger.error(f"Error summarizing text: {e}")
            return self.fallback_summarize(text)

    def fallback_summarize(self, text):
        # Simple extractive summary: first 150 words
        words = text.split()[:150]
        return ' '.join(words) + '...'
