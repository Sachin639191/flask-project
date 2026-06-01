from pymongo import MongoClient

client = MongoClient(
    "mongodb+srv://<studentadmin>:<YourStrongPassword123>@cluster1.ksguvmp.mongodb.net/?appName=Cluster1"
)

db = client["studentdb"]
collection = db["students"]