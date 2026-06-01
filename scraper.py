import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

url = "https://news.ycombinator.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

data = []

current_time = datetime.now()

titles = soup.find_all("span", class_="titleline")

for title in titles:

    headline = title.text

    link = title.find("a")["href"]

    data.append([
        headline,
        link,
        current_time
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Headline",
        "Link",
        "Scraped_Time"
    ]
)

df.to_csv("news.csv", index=False)

print("Project Completed Successfully")