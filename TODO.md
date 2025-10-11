# TODO: Make Project Work Properly - Real-time Data Fetching

- [x] Fix imports in scrapers/rss_parser.py, ai/summarizer.py, ai/categorizer.py (change 'core.logger' to 'logger')
- [x] Implement run_pipeline() in pipeline.py to fetch, summarize, categorize, and store articles
- [x] Add scheduled job in scheduler.py to run pipeline every 30 seconds
- [x] Test by running app.py and checking for new articles in web interface
