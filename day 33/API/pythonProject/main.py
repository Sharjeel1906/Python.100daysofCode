import requests
MY_LAT = 30.375320
MY_LONG = 69.345116
from datetime import datetime
response = requests.get(url="http://api.open-notify.org/iss-now.json")
response.raise_for_status()

data = response.json()
print(data)
longitude = data["iss_position"]["longitude"]
latitude = data["iss_position"]["latitude"]
iss_position = (longitude,latitude)
print(iss_position)
#
# parametres = {
#     "lat" : MY_LAT,
#     "lng": MY_LONG,
#     "formatted":0,
# }
#
# response = requests.get(url="https://api.sunrise-sunset.org/json",params =parametres )
# data = response.json()
# sunrise = data["results"]["sunrise"]
# print(sunrise.split("T")[1].split(":")[0])
# sunset = data["results"]["sunset"]
# print(sunset.split("T")[1].split(":")[0])
# time_now = datetime.now()
# print(time_now.hour)