"""
This file is outline of entire engine. Used for quick testing of the whole pipeline.
"""


from stages.stage1_transliterate import transliterate
from projects.college_projects.sympto.ml.stages.stage0_fuzzy_spellcheck import FuzzySpellChecker
from stages.stage2_tokenize import tokenize
from stages.stage3_symptom_entity import extract_symptoms
from projects.college_projects.sympto.ml.stages.stage4_extraction import (
    extract_severity,
    extract_duration,
    filter_negated_symptoms
)

print("Booting up Triage Engine...")
# Initialize the spell checker once so it loads the custom dictionary into RAM
spell_checker = FuzzySpellChecker()
print("Engine Ready.\n" + "="*30)

# text = "enaku rendu naala kaichal romba iruku"
text = input("Enter your symptoms in Tamil: ")
print(f"Input: {text}")

normalized = transliterate(text)
print(f"After Transliteration: {normalized}")

# --- STAGE 1B: FUZZY SPELLCHECK INJECTED HERE ---
spellchecked = spell_checker.correct_text(normalized)
print(f"After Spellcheck: {spellchecked}")

# Pass the cleanly spelled text to the tokenizer
tokens = tokenize(spellchecked)
print(f"After Tokenization: {tokens}")

symptoms = extract_symptoms(tokens)
print(f"Extracted Symptoms: {symptoms}")

# We pass the spellchecked string to the negation filter so it reads the clean words
symptoms = filter_negated_symptoms(spellchecked, symptoms)
print(f"Filtered Symptoms: {symptoms}")

severity = extract_severity(spellchecked)
print(f"Extracted Severity: {severity}")

duration = extract_duration(spellchecked)
print(f"Extracted Duration: {duration}")

print("\n--- FINAL JSON OUTPUT ---")
print({
    "symptoms": symptoms,
    "severity": severity,
    "duration_days": duration
})