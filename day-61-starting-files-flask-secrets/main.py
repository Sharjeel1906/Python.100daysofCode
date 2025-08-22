from cProfile import label

from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField
from wtforms.validators import DataRequired, ValidationError


def max_chr(password):
    if len(password)<8:
        raise ValidationError("Password must have 8 character")

class LoginForm(FlaskForm):
    email = StringField(label='email', validators=[DataRequired()])
    password = PasswordField(label='password', validators=[DataRequired()])
    submit = SubmitField(label='submit')


app = Flask(__name__)
app.secret_key = "killer503."

@app.route("/")
def home():
    return render_template('index.html')
@app.route("/login" ,methods=["GET","POST"])
def login():
    login_form = LoginForm()
    login_form.validate_on_submit()
    return render_template('login.html',form = login_form)


if __name__ == '__main__':
    app.run(debug=True)
