import streamlit as st
import requests

#Prepare API key and API url
api = "zQ2xbH7r8cLf4O5Xe52xsxhCkeRcwafG9fsgLMea"
url = ("https://api.nasa.gov/planetary/apod?"
        f"api_key={api}")


# Get the request data as dictionary
response1 = requests.get(url)
data = response1.json()

# Extract the image title, url and, explanation
title = data["title"]
image_url = data["url"]
explanation = data["explanation"]

#Download the image
image_filepath= "image.jpg"
response2 = requests.get(image_url)
with open(image_filepath, "wb") as file:
    file.write(response2.content)

st.title(title)
st.image(image_filepath)
st.write(explanation)
