import requests

from send_mail import sends_emails


api = "8911ee6898e24ebcb6bb72f974ba595c"
url = "https://newsapi.org/v2/everything?q=tesla&from=2025-02-05&sortBy=publishedAt&apiKey=8911ee6898e24ebcb6bb72f974ba595c"

# Make a request
request = requests.get(url)

# Get dictionary with data
content = request.json()

# Access the article titles and description
body= ""
for article in content["articles"]:
    if article["description"] is not None:
        body = body + article["title"] + "\n" + article["description"] + 2*"\n"

body = body.encode("utf-8")
sends_emails(message=body)