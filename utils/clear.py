from pymongo import MongoClient
uri = "mongodb+srv://vishaal19:master19@cluster0.l7uzj3v.mongodb.net/?retryWrites=true&w=majority&dbname=gdsconey"
database_name = "gdsconey"
collection_name = "OcrData"

client = MongoClient(uri)
db = client[database_name]
collection = db[collection_name]
collection.delete_many({})

