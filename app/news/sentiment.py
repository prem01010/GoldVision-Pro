from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def analyze_sentiment(texts: list):
    scores = [analyzer.polarity_scores(text)['compound'] for text in texts]
    avg = sum(scores) / len(scores)
    return "bullish" if avg > 0.05 else "bearish" if avg < -0.05 else "neutral"