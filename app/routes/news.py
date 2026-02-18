from fastapi import APIRouter
from app.news.scraper import scrape_news
from app.news.sentiment import analyze_sentiment

router = APIRouter()

@router.get("/sentiment")
def get_news_sentiment():
    try:
        articles = scrape_news()

        if not articles:
            return {
                "status": "no_news",
                "sentiment": "neutral",
                "articles": []
            }

        sentiment = analyze_sentiment(articles)

        return {
            "status": "ok",
            "sentiment": sentiment,
            "articles": articles
        }

    except Exception as e:
        return {
            "status": "error",
            "sentiment": "neutral",
            "message": str(e)
        }
