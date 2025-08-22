import random
import smtplib
mom_email = "jeela022@gmail.com"
password = "ekbsbwqhxoauakrp"
import datetime as dt
now = dt.datetime.now()
day = now.weekday()
if day == 0:
    with open("quotes.txt") as file:
        quotes = file.readlines()
        text = random.choice(quotes)
    with smtplib.SMTP("smtp.gmail.com") as connection:
         connection.starttls()
         connection.login(user=mom_email,password=password)
         connection.sendmail(from_addr=mom_email,to_addrs="sharjeelahmed1906@gmail.com",msg=f"Subject : Daily Quote \n\n\n {text}\n\n ")

