# Program 51: MongoDB: Book collection (create, insert, find, update, sort)
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["practicaldb"]
if "Book" not in db.list_collection_names():
    db.create_collection("Book")
books = db["Book"]
books.delete_many({})

books.insert_many([
    {"Book_name": "Python Programming", "Book_code": "B101", "Book_author": "Ravi", "Book_price": 750, "Book_publication_year": 2020},
    {"Book_name": "Data Structures", "Book_code": "B102", "Book_author": "Asha", "Book_price": 600, "Book_publication_year": 2018},
    {"Book_name": "Database Systems", "Book_code": "B103", "Book_author": "Mehta", "Book_price": 900, "Book_publication_year": 2022},
    {"Book_name": "Operating Systems", "Book_code": "B104", "Book_author": "Iyer", "Book_price": 450, "Book_publication_year": 2016},
    {"Book_name": "Computer Networks", "Book_code": "B105", "Book_author": "Singh", "Book_price": 550, "Book_publication_year": 2021},
])

print("Price 500 to 800:")
for b in books.find({"Book_price": {"$gte": 500, "$lte": 800}}, {"_id": 0}):
    print(b)

books.update_one({"Book_name": "Python Programming"}, {"$set": {"Book_price": 1000}})

print("Sorted by year:")
for b in books.find({}, {"_id": 0}).sort("Book_publication_year", 1):
    print(b)
