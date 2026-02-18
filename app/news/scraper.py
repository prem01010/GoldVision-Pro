import requests


def scrape_news():
    try:
        response = requests.get(
            "https://www.investing.com/commodities/gold-news",
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=5
        )

        if response.status_code != 200:
            return []

        # Simple keyword-based extraction
        content = response.text

        keywords = ["gold", "inflation", "federal reserve", "dollar", "rate"]

        articles = []
        for word in keywords:
            if word in content.lower():
                articles.append(f"Gold related news mentioning {word}")

        return articles[:5]

    except:
        return []
