# import csv
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     tempr = []
#     for row in data:
#         if row[1] != "temp":
#
#             tempr.append(int(row[1]))
#     print(tempr)

import pandas
data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")

gray_sq_count  = len(data[data["Primary Fur Color"]== "Gray"])
print(gray_sq_count)

