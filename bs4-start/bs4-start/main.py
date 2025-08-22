from bs4 import BeautifulSoup
import requests
response = requests.get("https://news.ycombinator.com/")
web_data = response.text

soup = BeautifulSoup(web_data,"html.parser")
points = [score.getText for score in soup.find_all(name="span",class_="score")]
print(points)




















#
# with open("website.html") as file:
#     content = file.read()
#
#
# soap = BeautifulSoup(content,"html.parser")
# #print(soap.title)
# #print(soap.title.string)
#
# # all_anchor_tags = soap.find_all(name="a")
# # print(all_anchor_tags)
# # for tag in all_anchor_tags:
# #     print(tag.getText())
# #
# # heading = soap.find(name="h1")
# # print(heading)
#
# name = soap.select_one("#name")
# print(name)
# headings = soap.select(".heading")
# print(headings)