import requests
from datetime import datetime
APP_ID = "45c72108"
APP_KEY = "bbb313c3cc814f24c655f2c0fb2322b8"
API = "https://trackapi.nutritionix.com/v2/natural/exercise"
SHEETY_API = "https://api.sheety.co/727718306caa3531bfd3e93abe916716/copyOfMyNutrition/workouts"
GENDER = "male"
WEIGHT_KG = 60
AGE = 18
exercise_text = input("Tell me what exercise you have done? ")
header = {
    "x-app-id":APP_ID,
    "x-app-key":APP_KEY,

}
parameters = {
    "query":exercise_text,
    "gender":GENDER,

    "age":AGE,
}

response = requests.post(url=API,headers=header,json=parameters)
result = response.json()

today_date = datetime.now().strftime("%d/%m/%Y")
today_time = datetime.now().strftime("%X")

header = {
    "Authorization": "Basic c2hhcmplZWw6a2lsbGVyNTAzLg"
}

for exercise in result["exercises"]:
     sheet_inputs={
        "workout": {
            #"name": "Sharjeel",
            #"email": "sharjeelahmed1906@gmail.com",
            "date": today_date,
            "time": today_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

sheet_response = requests.post(SHEETY_API,json=sheet_inputs,headers=header)
print(sheet_response.text)

