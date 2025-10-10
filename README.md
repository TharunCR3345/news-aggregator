# Web Mini Project: News Aggregator

A Flask-based web application for aggregating, summarizing, and categorizing news articles from various sources using AI-powered tools.

## Features

- **News Scraping**: Collects news from RSS feeds and web pages using multiple scrapers (RSS parser, web scraper, Scrapy spider).
- **AI Summarization**: Automatically summarizes articles using AI models.
- **AI Categorization**: Categorizes news articles into relevant topics.
- **Web Interface**: Simple web UI to view aggregated news.
- **Database Storage**: Stores news in SQLite databases.
- **Scheduling**: Supports scheduled news fetching.

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/TharunCR3345/web-mini-project.git
   cd web-mini-project
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   python app.py
   ```

4. Open your browser to `http://localhost:5000` (or the configured port).

## Usage

- Access the web interface to view news articles.
- Use the scrapers to fetch new articles.
- Configure sources in `config.py`.

## Project Structure

- `app.py`: Main Flask application.
- `ai/`: AI modules for summarization and categorization.
- `scrapers/`: Scraping modules for RSS and web content.
- `templates/`: HTML templates for the web UI.
- `static/`: CSS and other static files.
- `config.py`: Configuration settings.
- `models.py`: Database models.
- `pipeline.py`: Data processing pipeline.

## Contributing

Feel free to submit issues or pull requests.

## License

This project is licensed under the MIT License. See LICENSE for details.
