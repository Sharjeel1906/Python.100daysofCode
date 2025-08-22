
import requests
from twilio.rest import Client
account_sid = ""
auth_token = ""

api_key = ""
parametres= {
    "lat":22.396427,
    "lon":114.109497,
    "appid":api_key,
    "cnt":4,
}
response = requests.get(url="https://api.openweathermap.org/data/2.5/forecast?",params=parametres)
response.raise_for_status()
data=response.json()
will_rain = False
for hour_data in data["list"]:
    id = hour_data["weather"][0]["id"]
    if int(id)<700:
        will_rain = True

if will_rain:
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        body="It will be rain today so bring umbrella.",
        from_="+13368913473",
        to="+92 312 1198483",
    )
    print(message.status)
