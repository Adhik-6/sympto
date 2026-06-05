"""
We clean the dataset, train the model, evaluate it and finally save it.
"""


import os
import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score
from sklearn.calibration import CalibratedClassifierCV
from sklearn.svm import LinearSVC
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer


# 1. Load the dataset
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# IMPORTANT: Update this filename to whatever you named your combined 8k CSV!
FILE_PATH = os.path.abspath(os.path.join(SCRIPT_DIR, "../datasets/full_cleaned_dataset.csv"))

print("Loading data...")
df = pd.read_csv(FILE_PATH)

# ==========================================
# 2. DATA HYGIENE (Mandatory for LLM Data)
# ==========================================
initial_count = len(df)

# Drop empty rows
df = df.dropna(subset=['symptom_text', 'risk_tier'])

# 1. Drop EXACT duplicates first (e.g., both say CLINIC_24H)
# By not specifying a subset, it only drops rows where BOTH text and tier are identical.
df = df.drop_duplicates()

# 2. Drop CONTRADICTORY duplicates entirely (e.g., one says CLINIC_24H, one says HOME_CARE)
# By setting keep=False, if 'wife ku pregnancy discomfort' shows up more than once now, 
# it means the labels contradict, so we delete ALL versions of that row.
df = df.drop_duplicates(subset=['symptom_text'], keep=False)

# Shuffle the dataset randomly so the AI doesn't memorize the order
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

final_count = len(df)
print(f"Data cleaned! Dropped {initial_count - final_count} duplicate/empty rows.")
print(f"Final usable dataset size: {final_count} rows.\n")

# ==========================================
# 3. TRAINING THE MODEL
# ==========================================
X = df['symptom_text']
y = df['risk_tier']

# Split into Training (80%) and Testing (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

base_svm = LinearSVC(random_state=42, dual='auto', class_weight='balanced')

# Wrap it in CalibratedClassifierCV to enable predict_proba()
calibrated_svm = CalibratedClassifierCV(estimator=base_svm, method='sigmoid')

model = make_pipeline(
    TfidfVectorizer(ngram_range=(1, 2), lowercase=True),
    calibrated_svm
)

print("Training model...")
model.fit(X_train, y_train)

# ==========================================
# 4. EVALUATION
# ==========================================
print("\n--- Model Evaluation ---")
predictions = model.predict(X_test)
print(f"Overall Accuracy: {accuracy_score(y_test, predictions):.2f}\n")
print(classification_report(y_test, predictions))

# ==========================================
# 5. LIVE TEST (Test it yourself!)
# ==========================================
print("\n--- Live Test ---")
test_phrases = [
    "enaku 2 naala romba kaichal iruku",        # Expected: CLINIC_24H
    "moochu kashtam ah iruku udane vanga",      # Expected: ER_NOW
    "light ah thala vali paravala",             # Expected: HOME_CARE
    "intha mathirai eppo podanum",              # Expected: CALL_ASHA
    "திடீர்னு மயக்கம் போட்டு விழுந்துட்டாரு"          # Expected: ER_NOW (Pure Tamil test)
]

for phrase in test_phrases:
    prediction = model.predict([phrase])[0]
    print(f"Input: '{phrase}'\n-> Predicted Tier: {prediction}\n")

# Save trained model
joblib.dump(model, os.path.join(SCRIPT_DIR, "../models/svm_triage_model.pkl"))
print(f"Model trained and saved successfully in ../models/svm_triage_model.pkl")