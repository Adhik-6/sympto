"""
Run this once to generate the `./datasets/tanglish_medical_freq.txt` file that contains the frequency of every unique character. This is used for fuzzy matching usingthe SympSpell library.
"""


import os
import pandas as pd
from collections import Counter
import re


# Paths
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_PATH = os.path.abspath(os.path.join(SCRIPT_DIR, "../datasets/full_cleaned_dataset.csv"))
DICT_OUTPUT_PATH = os.path.abspath(os.path.join(SCRIPT_DIR, "../datasets/tanglish_medical_freq.txt"))

print("Building custom SymSpell dictionary...")

# 1. Load dataset
df = pd.read_csv(DATASET_PATH)

# 2. Extract all text and tokenize
all_text = " ".join(df['symptom_text'].astype(str).tolist()).lower()

# Extract only alphanumeric words (handles both English and Tamil characters natively)
words = re.findall(r'\w+', all_text)

# 3. Count frequencies
word_counts = Counter(words)

# 4. Save to SymSpell format (word frequency)
with open(DICT_OUTPUT_PATH, 'w', encoding='utf-8') as f:
    for word, count in word_counts.items():
        f.write(f"{word} {count}\n")

print(f"Dictionary built successfully! Added {len(word_counts)} unique words.")
print(f"Saved to: {DICT_OUTPUT_PATH}")