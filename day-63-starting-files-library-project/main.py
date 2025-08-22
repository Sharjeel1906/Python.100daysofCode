
from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)

all_books = []



@app.route('/')
def home():
    return render_template("index.html",all_books=all_books,len = len(all_books))

@app.route("/add",methods=["GET","POST"])
def add():
    if request.method=="POST":
        dict = {"book name":request.form["book"],
                "author name":request.form["author"],
                "rating":request.form["rate"],}
        all_books.append(dict)
        print(all_books)
        return redirect(url_for('home'))
    return render_template("add.html")

if __name__ == "__main__":
    app.run(debug=True)

