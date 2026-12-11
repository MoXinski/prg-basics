basic_data = {
   "name":"Barbara",
   "age":21
}

advanced_data = {
   "status":"student",
   "married":False,
   "interest":["reading","swimming"]
}

person={}

for data in advanced_data:
    person[data] = advanced_data[data]

for data in basic_data:
    person[data] = basic_data[data]

for info in person:
    print(person[info])