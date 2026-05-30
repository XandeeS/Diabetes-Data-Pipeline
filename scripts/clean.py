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
# 3. CLEAN COLUMN NAMES (remove spaces)
# ============================================================
df.columns = df.columns.str.strip()

# ============================================================
# 4. CLEAN GLUCOSE (remove units like "mg/dL", replace "?" with NaN)
# ============================================================
df['Glucose'] = df['Glucose'].astype(str).str.replace('mg/dL', '', regex=False).str.strip()
df['Glucose'] = pd.to_numeric(df['Glucose'], errors='coerce')

# ============================================================
# 5. CLEAN NUMERIC COLUMNS (remove units, convert to number)
# ============================================================
df['Body Mass Index'] = df['Body Mass Index'].astype(str).str.replace('bmi', '', regex=False).str.strip()
df['Body Mass Index'] = pd.to_numeric(df['Body Mass Index'], errors='coerce')

numeric_cols = ['Pregnancies', 'Glucose', 'Blood Pressure', 'Skin Thickness',
                'Insulin', 'Body Mass Index', 'Diabetes Pedigree Function', 'Age']

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Fix negative pregnancies (impossible)
df['Pregnancies'] = df['Pregnancies'].apply(lambda x: np.nan if x < 0 else x)

# ============================================================
# 6. FILL MISSING NUMERIC VALUES WITH MEDIAN
# ============================================================
for col in numeric_cols:
    median = df[col].median()
    df[col] = df[col].fillna(median)

# ============================================================
# 7. CLEAN OUTCOME (standardize to 0 and 1)
# ============================================================
df['Outcome'] = df['Outcome'].astype(str).str.strip().str.lower()
df['Outcome'] = df['Outcome'].replace({
    'positive': '1',
    'negative': '0',
    '?': np.nan,
    'nan': np.nan
})
df['Outcome'] = pd.to_numeric(df['Outcome'], errors='coerce')
df['Outcome'] = df['Outcome'].fillna(df['Outcome'].median())
df['Outcome'] = df['Outcome'].astype(int)

# ============================================================
# 8. CLEAN CATEGORICAL COLUMNS
# ============================================================

# BMI Category
df['BMI Category'] = df['BMI Category'].astype(str).str.strip().str.lower()
df['BMI Category'] = df['BMI Category'].replace({
    'normal-weight': 'normal',
    'under wt': 'underweight',
    'unknown': np.nan,
    'nan': np.nan,
    'nat': np.nan
})
df['BMI Category'] = df['BMI Category'].fillna('unknown')

# Clinic Region
df['Clinic Region'] = df['Clinic Region'].astype(str).str.strip().str.lower()
df['Clinic Region'] = df['Clinic Region'].replace({
    'n': 'north',
    'south-side': 'south',
    '?': np.nan,
    'nan': np.nan
})
df['Clinic Region'] = df['Clinic Region'].fillna('unknown')

# Care Path
df['Care Path'] = df['Care Path'].astype(str).str.strip().str.lower()
df['Care Path'] = df['Care Path'].replace({
    'high-risk': 'high risk',
    'urgent monitoring': 'high risk',
    'routine': 'routine follow-up',
    'nan': np.nan
})
df['Care Path'] = df['Care Path'].fillna('unknown')

# Patient Segment
df['Patient Segment'] = df['Patient Segment'].astype(str).str.strip().str.lower()
df['Patient Segment'] = df['Patient Segment'].replace({
    '?': np.nan,
    'nan': np.nan
})
df['Patient Segment'] = df['Patient Segment'].fillna('unknown')

# ============================================================
# 9. SAVE CLEAN DATA
# ============================================================
df.to_csv('data/diabetes-clean.csv', index=False)

print(f"Clean shape: {df.shape}")
print()
print("=== Missing values after cleaning ===")
print(df.isnull().sum())
print()
print("=== Sample ===")
print(df.head())
print()
print("Done! File saved to data/diabetes-clean.csv")