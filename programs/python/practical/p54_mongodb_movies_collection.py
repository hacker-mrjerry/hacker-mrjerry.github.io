# Program 54: MongoDB: movies collection
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["practicaldb"]
movies = db["movies"]
movies.delete_many({})

movies.insert_many([
    {"title": "Sunrise Story", "writer": "A. Writer", "year": 1995, "actors": ["Raj Kapoor", "Nargis"], "director": "Raj Kapoor"},
    {"title": "Moon Dance", "writer": "B. Writer", "year": 1978, "actors": ["Amitabh Bachchan", "Rekha"], "director": "Mani Sen"},
    {"title": "City Lights", "writer": "C. Writer", "year": 1992, "actors": ["Amitabh Bachchan"], "director": "Raj Kapoor"},
    {"title": "Ocean Song", "writer": "D. Writer", "year": 2005, "actors": ["Sanjay Dutt"], "director": "Ravi Varma"},
    {"title": "Old Village", "writer": "E. Writer", "year": 2015, "actors": ["Nana Patekar"], "director": "Ajay Rao"},
])
print("Sample data added. Change titles and names to your own movies if you like.")

print("i) All documents:")
for m in movies.find({}, {"_id": 0}):
    print(m)

print("ii) Director is Raj Kapoor:")
for m in movies.find({"director": "Raj Kapoor"}, {"_id": 0}):
    print(m)

print("iii) Amitabh Bachchan in the actors list:")
for m in movies.find({"actors": "Amitabh Bachchan"}, {"_id": 0}):
    print(m)

print("iv) Released in the 1990s:")
for m in movies.find({"year": {"$gte": 1990, "$lte": 1999}}, {"_id": 0}):
    print(m)

print("v) Before 2000 OR after 2010:")
for m in movies.find({"$or": [{"year": {"$lt": 2000}}, {"year": {"$gt": 2010}}]}, {"_id": 0}):
    print(m)

movies.update_many({"director": "Raj Kapoor"}, {"$set": {"rating": 8}})
print("vi) Added a new field 'rating' to Raj Kapoor movies.")

movies.delete_one({"title": "Old Village"})
print("vii) Deleted the movie 'Old Village'.")
