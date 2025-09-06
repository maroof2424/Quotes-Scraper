import json 
import requests
import os
from bs4 import BeautifulSoup


BASE_URL = "http://quotes.toscrape.com"
quotes_data = []
page_url = "/page/1"

while page_url:
    response = requests.get(BASE_URL + page_url)
    soup = BeautifulSoup(response.text,"html.parser")


    quotes = soup.find_all("div",class_="quote")
    for quote in quotes:
        text = quote.find("span",class_="text").get_text()
        author = quote.find("small",class_="author").get_text()
        tags = [tag.get_text() for tag in quote.find_all("a",class_="tag")]

        quotes_data.append({
            "text":text,
            "author":author,
            "tags":tags,
        })

    
    next_button = soup.find("li",class_="next")
    if next_button:
        page_url = next_button.find("a")["href"]
    else:
        page_url = None

os.makedirs("Data",exist_ok=True)

with open("Data/qoutes.json","w",encoding="utf-8") as f:
    json.dump(quotes_data,f,ensure_ascii=False,indent=4)


print(f"Scraped {len(quotes_data)} qoutes from all pages")