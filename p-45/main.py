from bs4 import BeautifulSoup
import requests

response = requests.get("https://news.ycombinator.com/news")
contents = response.text

soup = BeautifulSoup(contents, "html.parser")

print(soup.find_all(name="span", class_="titleline"))