import requests
from config import NEWS_API_KEY


def get_news():

    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"

    try:

        response = requests.get(url)

        data = response.json()

        articles = data["articles"][:5]

        news = ""

        for i, article in enumerate(articles):

            news += f"{i+1}. {article['title']}\n"

        return news

    except Exception:

        return "Unable to fetch news."