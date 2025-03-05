import requests


api = "8911ee6898e24ebcb6bb72f974ba595c"
url = "https://newsapi.org/v2/everything?q=tesla&from=2025-02-05&sortBy=publishedAt&apiKey=8911ee6898e24ebcb6bb72f974ba595c"

# Make a request
request = requests.get(url)

# Get dictionary with data
content = request.json()

# Access the article titles and description
for article in content["articles"]:
    print(article["title"])
    print(article["description"])