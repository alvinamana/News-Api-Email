import requests

from send_mail import sends_emails
topic= "tesla"

api = "8911ee6898e24ebcb6bb72f974ba595c"
url = ("https://newsapi.org/v2/everything?"
       f"q=tesla&"
       "from=2025-02-05&"
       "sortBy=publishedAt&"
       "apiKey=8911ee6898e24ebcb6bb72f974ba595c&language=en")

# Make a request
request = requests.get(url)

# Get dictionary with data
content = request.json()

# Access the article titles and description
body = "Subject: Today's News\n"
for article in content["articles"][:20]:
    if article["description"] is not None:
        body +=  article["title"]\
                + "\n" + article["description"]\
                +"\n" + article["url"] + 2*"\n"

body = body.encode("utf-8")
sends_emails(message=body)