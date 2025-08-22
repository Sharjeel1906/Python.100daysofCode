from flask import Flask,render_template,request
app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["POST"])
def receive_data():
    name = request.form["username"]

    phone = request.form["phone number"]
    email = request.form["Email id"]
    return f"💪 <h1> Name={name}   Phone={phone}  email={email}</h1>"


if __name__ == "__main__":
    app.run(debug=True)