import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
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

# ============================================================
# 2. FETCH DATA FROM MONGODB
# ============================================================
uri = (f"mongodb://{MONGO_CONFIG['user']}:{MONGO_CONFIG['password']}"
       f"@{MONGO_CONFIG['host']}:{MONGO_CONFIG['port']}/")
client = MongoClient(uri)
db = client[MONGO_CONFIG["database"]]
collection = db["patients"]

documents = list(collection.find({}, {"_id": 0}))
df = pd.DataFrame(documents)
client.close()

print(f"Loaded {len(df)} documents from MongoDB")
print()

# ============================================================
# 3. BASIC STATISTICS
# ============================================================
print("=== Basic Statistics ===")
print(df.describe())
print()
print("=== Missing Values ===")
print(df.isnull().sum())
print()

# ============================================================
# 4. HANDLE NULLS (Data Scientist work)
# ============================================================
numeric_cols = ['Pregnancies', 'Glucose', 'Blood Pressure', 'Skin Thickness',
                'Insulin', 'Body Mass Index', 'Diabetes Pedigree Function', 'Age']

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# Standardize categorical columns
df['BMI Category'] = df['BMI Category'].astype(str).str.strip().str.lower()
df['BMI Category'] = df['BMI Category'].replace({
    'normal-weight': 'normal', 'under wt': 'underweight',
    'unknown': 'unknown', 'nan': 'unknown'
})

df['Clinic Region'] = df['Clinic Region'].astype(str).str.strip().str.lower()
df['Clinic Region'] = df['Clinic Region'].replace({'n': 'north', 'south-side': 'south', 'nan': 'unknown'})

df['Care Path'] = df['Care Path'].astype(str).str.strip().str.lower()
df['Care Path'] = df['Care Path'].replace({
    'high-risk': 'high risk', 'urgent monitoring': 'high risk',
    'routine': 'routine follow-up', 'nan': 'unknown'
})

df['Patient Segment'] = df['Patient Segment'].astype(str).str.strip().str.lower()
df['Patient Segment'] = df['Patient Segment'].replace({'nan': 'unknown'})

df['Outcome'] = df['Outcome'].astype(str).str.strip().str.lower()
df['Outcome'] = df['Outcome'].replace({'positive': '1', 'negative': '0', '?': None, 'nan': None})
df['Outcome'] = pd.to_numeric(df['Outcome'], errors='coerce')
df['Outcome'] = df['Outcome'].fillna(df['Outcome'].median()).astype(int)

# ============================================================
# 5. PLOTS
# ============================================================
os.makedirs('eda_plots', exist_ok=True)

# Plot 1 - Outcome distribution
plt.figure(figsize=(6, 4))
df['Outcome'].value_counts().plot(kind='bar', color=['steelblue', 'salmon'])
plt.title('Outcome Distribution (0 = No Diabetes, 1 = Diabetes)')
plt.xlabel('Outcome')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('eda_plots/outcome_distribution.png')
plt.close()
print("Saved: outcome_distribution.png")

# Plot 2 - Age distribution
plt.figure(figsize=(8, 4))
sns.histplot(df['Age'], bins=20, kde=True, color='steelblue')
plt.title('Age Distribution')
plt.xlabel('Age')
plt.tight_layout()
plt.savefig('eda_plots/age_distribution.png')
plt.close()
print("Saved: age_distribution.png")

# Plot 3 - Glucose by Outcome
plt.figure(figsize=(8, 4))
sns.boxplot(x='Outcome', y='Glucose', data=df, palette='Set2')
plt.title('Glucose Levels by Outcome')
plt.tight_layout()
plt.savefig('eda_plots/glucose_by_outcome.png')
plt.close()
print("Saved: glucose_by_outcome.png")

# Plot 4 - Correlation heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(df[numeric_cols + ['Outcome']].corr(), annot=True, fmt='.2f', cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('eda_plots/correlation_heatmap.png')
plt.close()
print("Saved: correlation_heatmap.png")

# Plot 5 - BMI Category distribution
plt.figure(figsize=(8, 4))
df['BMI Category'].value_counts().plot(kind='bar', color='steelblue')
plt.title('BMI Category Distribution')
plt.xlabel('BMI Category')
plt.ylabel('Count')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('eda_plots/bmi_category.png')
plt.close()
print("Saved: bmi_category.png")

print()
print("EDA complete! All plots saved to eda_plots/")