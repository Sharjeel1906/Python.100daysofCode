import requests
from bs4 import BeautifulSoup

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

# Write your code below this line 👇
response = requests.get(url =URL)
data = response.text
soup = BeautifulSoup(data,"html.parser")
movies = soup.find_all(name="h3",class_="title")
text=[]
for movie in movies:
    movie_text = movie.getText()
    text.append(movie_text)


text.reverse()
with open("file.txt","w") as file:
     for movie in text:
        file.write(f"{movie}\n")



