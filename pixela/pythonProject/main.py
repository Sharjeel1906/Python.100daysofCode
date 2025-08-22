import requests
from datetime import datetime
USER_NAME = "sharjeel1906"
TOKEN = "yfufyuyuwdu"

pixela_api = "https://pixe.la/v1/users"
params = {
    "token":TOKEN,
    "username":USER_NAME,
    "agreeTermsOfService":"yes",
    "notMinor":"yes",
}
# response = requests.post(url=pixela_api,json=params)
# print(response.text)
graph_api = f"{pixela_api}/{USER_NAME}/graphs"
headers = {
    "X-USER-TOKEN":TOKEN,
}
graph_config = {
    "id":"graph1",
    "name":"Coding graph",
    "unit":"min",
    "type":"int",
    "color":"momiji"
}
# response = requests.post(url=graph_api,json=graph_config,headers=headers)
# print(response.text)

pixel_api = f"{graph_api}/graph1"

pixel_header = {
    "X-USER-TOKEN":TOKEN,
}
time_now = datetime.now().strftime("%Y%m%d")
pixel_config = {
    "date":time_now,
    "quantity":input("How many minutes you code?"),
}


response = requests.post(url=pixel_api,json=pixel_config,headers=pixel_header)
print(response.text)

update_api = f"{pixel_api}/{time_now}"
# response = requests.put(url=update_api,json=pixel_config,headers=pixel_header)
# print(response.text)

# response = requests.delete(url=update_api,headers=pixel_header)
# print(response.text)