import lxml

import requests
from bs4 import BeautifulSoup
import smtplib
import os
from dotenv import load_dotenv
load_dotenv()

target_price = 80
URL = ("https://www.amazon.com/dp/B075CYMYK6?ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6&th=1")
header = {
    'Accept-Language' :"en-US,en;q=0.9" ,
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)"
                 " Chrome/129.0.0.0 Safari/537.36",
}
#
# header = {
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
#     "Accept-Encoding": "gzip, deflate, br, zstd",
#     "Accept-Language": "en-US,en;q=0.9",
#     "Host": "httpbin.org",
#     "Priority": "u=0, i",
#     "Sec-Ch-Ua": "\"Google Chrome\";v=\"129\", \"Not=A?Brand\";v=\"8\", \"Chromium\";v=\"129\"",
#     "Sec-Ch-Ua-Mobile": "?0",
#     "Sec-Ch-Ua-Platform": "\"Windows\"",
#     "Sec-Fetch-Dest": "document",
#     "Sec-Fetch-Mode": "navigate",
#     "Sec-Fetch-Site": "cross-site",
#     "Sec-Fetch-User": "?1",
#     "Upgrade-Insecure-Requests": "1",
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
#     "X-Amzn-Trace-Id": "Root=1-66edb3ae-14387f811132c7ea38df436c"
# }
response = requests.get(URL,header)
soup = BeautifulSoup(response.content, "html.parser")
# Check you are getting the actual Amazon page back and not something else:
#print(soup.prettify())

# Find the HTML element that contains the price
price = soup.find(class_="a-offscreen").get_text()
price_without_sign = price.split("$")[1]
print(price_without_sign)

if float(price_without_sign)< float(target_price):
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=os.environ["mom_email"],password=os.environ["password"])
        connection.sendmail(from_addr=os.environ["mom_email"],to_addrs="sharjeelahmed1906@gmail.com",msg=
                            f"Subject:Prize Alert \n\n Prize is below {target_price}$.\n\nPrice of instant pot is {price}$."
                            f"\n\nHere is the link {URL}.\n\nClick the link and buy.")