from random import random

from flask import Flask
import random
app = Flask(__name__)

@app.route("/")

def header():
    return ("<h1><b>Guess the number between 1 and 9</b></h1>"
            "<img src='https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExaXhmejhyb2VwZXcwOHI3YjJpdzZvOHM0YmpyNW02ZW4yajVkOTl4eiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/3o7aCSPqXE5C6T8tBC/giphy.webp'>")


num = random.randint(0, 9)
@app.route("/<int:number>")
def guess(number):

    if number <num:
        return ("<h1 style=color:red><b>The number is too low !!</b></h1>"
                "<img src='https://i.giphy.com/jD4DwBtqPXRXa.webp'>")
    elif number>num:
        return ("<h1 style=color:green><b>The number is too high !!</b></h1>"
                "<img src='https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExM2JwYXNua3kwcWpnZnU3d2EzM2Vvb3NhNWl5aW5jcTJpYm5haXlrMyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/3o6ZtaO9BZHcOjmErm/giphy.webp'>")
    else:
        return (f"<h1 style=color:yellow><b>The number is {num} You won!!</b></h1>"
                "<img src='https://i.giphy.com/4T7e4DmcrP9du.webp'>")
if __name__ == "__main__":
    app.run(debug=True)
