import pandas as pd
from pymongo import MongoClient
from dotenv import load_dotenv
import os

# ============================================================
# 1. LOAD ENVIRONMENT VARIABLES
# ============================================================
load_dotenv()

MONGO_CONFIG = {
    "user": os.getenv("MONGO_ROOT_USERNAME"),
    "password": os.getenv("MONGO_ROOT_PASSWORD"),
    "host": "localhost",
    "port": int(os.getenv("MONGO_PORT")),
    "database": os.getenv("MONGO_DATABASE")
}

COLLECTION_NAME = "patients"


# ============================================================
# 2. DATABASE CONNECTION CLASS
# ============================================================
class MongoDatabase:
    def __init__(self, config):
        self.config = config
        self.client = None
        self.database = None

    def connect(self):
        uri = (f"mongodb://{self.config['user']}:{self.config['password']}"
               f"@{self.config['host']}:{self.config['port']}/")
        self.client = MongoClient(uri)
        self.database = self.client[self.config["database"]]
        self.client.admin.command("ping")
        print("Connected to MongoDB!")

    def get_collection(self, collection_name):
        return self.database[collection_name]

    def close(self):
        if self.client:
            self.client.close()
            print("Connection closed.")


# ============================================================
# 3. CRUD EXECUTOR CLASS
# ============================================================
class MongoExecutor:
    def __init__(self, collection):
        self.collection = collection

    def insert_many(self, documents):
        return self.collection.insert_many(documents)

    def select(self, filter_query=None, projection=None, limit=10):
        return list(self.collection.find(filter_query or {}, projection or {}).limit(limit))

    def count_documents(self, filter_query=None):
        return self.collection.count_documents(filter_query or {})

    def drop(self):
        self.collection.drop()


# ============================================================
# 4. INGESTION FUNCTION
# ============================================================
def ingest_data(executor, csv_path):
    df = pd.read_csv(csv_path)
    documents = df.to_dict(orient="records")
    result = executor.insert_many(documents)
    return {"inserted_count": len(result.inserted_ids)}


# ============================================================
# 5. MAIN
# ============================================================
db = MongoDatabase(MONGO_CONFIG)
db.connect()

collection = db.get_collection(COLLECTION_NAME)
executor = MongoExecutor(collection)

# Clear collection if it already exists
executor.drop()

# Ingest clean data
result = ingest_data(executor, "data/diabetes-clean.csv")
print(f"Inserted: {result['inserted_count']} documents")

# Validation checks
print(f"Total documents in collection: {executor.count_documents()}")
print(f"Sample document:")
sample = executor.select(limit=1)
print(sample[0])

db.close()