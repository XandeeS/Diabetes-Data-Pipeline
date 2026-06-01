import pandas as pd
import numpy as np

# ============================================================
# 1. LOAD DATA
# ============================================================
df = pd.read_csv('data/diabetes-dirty.csv', sep=';')
print(f"Original shape: {df.shape}")

# ============================================================
# 2. REMOVE USELESS COLUMNS
# ============================================================
df = df.drop(columns=['Unnamed: 0', ' Index '])

# ============================================================
# 3. CLEAN COLUMN NAMES
# ============================================================
df.columns = df.columns.str.strip()

# ============================================================
# 4. FIX DATA TYPES
# ============================================================
# Remove units from Glucose
df['Glucose'] = df['Glucose'].astype(str).str.replace('mg/dL', '', regex=False).str.strip()
df['Glucose'] = pd.to_numeric(df['Glucose'], errors='coerce')

# Remove units from Body Mass Index
df['Body Mass Index'] = df['Body Mass Index'].astype(str).str.replace('bmi', '', regex=False).str.strip()
df['Body Mass Index'] = pd.to_numeric(df['Body Mass Index'], errors='coerce')

# Convert all numeric columns
numeric_cols = ['Pregnancies', 'Glucose', 'Blood Pressure', 'Skin Thickness',
                'Insulin', 'Body Mass Index', 'Diabetes Pedigree Function', 'Age']
for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Fix impossible values 
df['Pregnancies'] = df['Pregnancies'].apply(lambda x: np.nan if pd.notna(x) and x < 0 else x)

# ============================================================
# 5. SAVE — nulls and outliers 
# ============================================================
df.to_csv('data/diabetes-clean.csv', index=False)

print(f"Clean shape: {df.shape}")
print()
print("=== Missing values (to be handled by Data Scientist) ===")
print(df.isnull().sum())
print()
print("Done! File saved to data/diabetes-clean.csv")