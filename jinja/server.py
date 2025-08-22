from flask import Flask,render_template
import requests


app = Flask(__name__)

@app.route("/")

def home():
    return "<h1>Hello World!</h1>"

@app.route("/guess/<name>")
def guess(name):
    gender_api = f"https://api.genderize.io?name={name}"
    age_api = f"https://api.agify.io?name={name}"
    response = requests.get(url=gender_api)
    age_response = requests.get(url=age_api)
    age_data=age_response.json()
    age = age_data["age"]
    gender_data = response.json()
    gender = gender_data["gender"]
    return render_template("index.html",name=name.title(),gender=gender,age=age)
@app.route("/blog")
def blog():
    api = " https://api.npoint.io/c790b4d5cab58020d391"
    response = requests.get(url=api)
    data = response.json()
    return render_template("blog.html",blog_data=data)
if __name__ == "__main__":
    app.run(debug=True)