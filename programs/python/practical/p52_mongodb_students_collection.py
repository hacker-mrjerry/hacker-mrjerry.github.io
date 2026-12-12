# Program 52: MongoDB: students collection
from pymongo import MongoClient, DESCENDING

client = MongoClient("mongodb://localhost:27017/")
db = client["practicaldb"]
students = db["students"]
students.delete_many({})

students.insert_many([
    {"roll_no": 1, "name": "Anita", "course": "MCA", "marks": 82},
    {"roll_no": 2, "name": "Bharat", "course": "MCA", "marks": 68},
    {"roll_no": 3, "name": "Chitra", "course": "MCA", "marks": 91},
    {"roll_no": 4, "name": "Dev", "course": "MCA", "marks": 75},
    {"roll_no": 5, "name": "Esha", "course": "MCA", "marks": 79},
])

print("Marks greater than 75:")
for s in students.find({"marks": {"$gt": 75}}, {"_id": 0}):
    print(s)

print("Only name and marks:")
for s in students.find({}, {"_id": 0, "name": 1, "marks": 1}):
    print(s)

print("Sorted by marks (high to low):")
for s in students.find({}, {"_id": 0}).sort("marks", DESCENDING):
    print(s)

print("Total students:", students.count_documents({}))
