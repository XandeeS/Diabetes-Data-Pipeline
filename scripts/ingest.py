import pandas as pd
from pymongo import MongoClient

# ============================================================
# 1. CONNECT TO MONGODB
# ============================================================
client = MongoClient("mongodb://admin:admin123@localhost:27017/")
db = client["diabetes_db"]
collection = db["patients"]

# ============================================================
# 2. LOAD CLEAN DATA
# ============================================================
df = pd.read_csv("data/diabetes-clean.csv")
print(f"Rows to insert: {len(df)}")

# ============================================================
# 3. INSERT INTO MONGODB
# ============================================================
collection.drop()  # clear collection if it already exists
records = df.to_dict(orient="records")
collection.insert_many(records)

print(f"Inserted {collection.count_documents({})} documents into MongoDB!")
print("Done!")