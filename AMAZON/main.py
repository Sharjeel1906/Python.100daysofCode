from bs4 import BeautifulSoup
import requests
response = requests.get("https://news.ycombinator.com/")
web_data = response.text

soup = BeautifulSoup(web_data,"html.parser")
print(soup.text)
