from flask import Flask, render_template,request
import requests
import smtplib
mom_email = "jeela022@gmail.com"
password = "ekbsbwqhxoauakrp"

# USE YOUR OWN npoint LINK! ADD AN IMAGE URL FOR YOUR POST. 👇
posts = requests.get("https://api.npoint.io/c790b4d5cab58020d391").json()

app = Flask(__name__)


@app.route('/')
def get_all_posts():
    return render_template("index.html", all_posts=posts)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        data = request.form
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=mom_email, password=password)
            connection.sendmail(from_addr=mom_email, to_addrs="sharjeelahmed1906@gmail.com",
                                msg=f"Subject : Customer reply \n\n Username={data['username']}\n\nEmail={data['email']}"
                                    f"\n\n\nPhone={data['phone']} \n\n\n {data['message']}")
        return render_template("contact.html", msg_sent=True)
    return render_template("contact.html", msg_sent=False)




@app.route("/post/<int:index>")
def show_post(index):
    requested_post = None
    for blog_post in posts:
        if blog_post["id"] == index:
            requested_post = blog_post
    return render_template("post.html", post=requested_post)




if __name__ == "__main__":
    app.run(debug=True)
