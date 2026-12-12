# Program 53: MongoDB: restaurants collection
from pymongo import MongoClient, ASCENDING

client = MongoClient("mongodb://localhost:27017/")
db = client["practicaldb"]
rest = db["restaurants"]
rest.delete_many({})

rest.insert_many([
    {"restaurant_id": "R1", "name": "Spice Hut", "establishment_year": 2019, "cuisine": "Indian", "score": 92},
    {"restaurant_id": "R2", "name": "Pasta Point", "establishment_year": 2015, "cuisine": "Italian", "score": 85},
    {"restaurant_id": "R3", "name": "Sushi Bay", "establishment_year": 2019, "cuisine": "Japanese", "score": 95},
    {"restaurant_id": "R4", "name": "Burger Barn", "establishment_year": 2020, "cuisine": "American", "score": 78},
    {"restaurant_id": "R5", "name": "Taco Town", "establishment_year": 2012, "cuisine": "Mexican", "score": 91},
])

print("i) All documents:")
for r in rest.find({}, {"_id": 0}):
    print(r)

print("ii) Only 4 fields:")
for r in rest.find({}, {"_id": 0, "restaurant_id": 1, "name": 1, "establishment_year": 1, "cuisine": 1}):
    print(r)

print("iii) Score greater than 90:")
for r in rest.find({"score": {"$gt": 90}}, {"_id": 0}):
    print(r)

print("iv) Names A to Z:")
for r in rest.find({}, {"_id": 0, "name": 1}).sort("name", ASCENDING):
    print(r)

rest.update_many({"establishment_year": 2019}, {"$inc": {"score": 2}})
print("v) Score of 2019 restaurants increased by 2 points.")
