from pymongo import MongoClient

uri = "mongodb+srv://studentadmin:Sachin91@cluster1.ksguvmp.mongodb.net/?appName=Cluster1"

client = MongoClient(uri)

try:
    client.admin.command("ping")
    print("MongoDB Connected Successfully")
except Exception as e:
    print("MongoDB Error:", e)
