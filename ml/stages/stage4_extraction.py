from data.metadata_map import (INTENSIFIERS, NUMBER_MAP, TIME_UNITS, NEGATION_WORDS)
import re


def extract_severity(text):
    text = text.lower()
    for word, level in INTENSIFIERS.items():
        if word in text:
            return level
    return "UNKNOWN"

def extract_duration(text):
    text = text.lower()
    
    # 1. Check for explicit digits first (e.g., "58 naal", "3 days")
    # \d+ means "one or more digits". \s* means "optional spaces".
    unit_pattern = "|".join(TIME_UNITS) # Creates "days|naal|vaaram..."
    match = re.search(rf'(\d+)\s*({unit_pattern})', text)
    
    if match:
        return int(match.group(1)) # Returns the integer 58
        
    # 2. Fallback to Tanglish word map (e.g., "oru naal")
    words = text.split()
    for i, word in enumerate(words):
        if word in NUMBER_MAP:
            if i + 1 < len(words) and words[i+1] in TIME_UNITS:
                return NUMBER_MAP[word]
                
    return "UNKNOWN"

def filter_negated_symptoms(transliterated_text, extracted_symptoms):
    valid_symptoms = []
    text = transliterated_text.lower()
    
    for item in extracted_symptoms:
        sym = item["symptom"].lower() # e.g., 'fever'
        
        # 1. Check Tanglish Postfix (e.g., "fever illa")
        is_negated = any(f"{sym} {neg}" in text for neg in NEGATION_WORDS)
        
        # 2. Check English Prefix (e.g., "don't have fever")
        is_negated = is_negated or any(f"{neg} {sym}" in text for neg in NEGATION_WORDS)
        
        if not is_negated:
            valid_symptoms.append(item)
            
    return valid_symptoms