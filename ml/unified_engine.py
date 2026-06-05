"""
This is the main file that runs the entire appication, starting from the rule based engine to trained model.
"""

import os
import json
import joblib
from stages.stage1_transliterate import transliterate
from projects.college_projects.sympto.ml.stages.stage0_fuzzy_spellcheck import FuzzySpellChecker
from stages.stage2_tokenize import tokenize
from stages.stage3_symptom_entity import extract_symptoms
from projects.college_projects.sympto.ml.stages.stage4_extraction import (
    extract_severity,
    extract_duration,
    filter_negated_symptoms
)

class UnifiedTriageEngine:
    def __init__(self):
        print("Initializing Unified Triage Engine...")
        # 1. Initialize the fuzzy spellchecker
        self.spell_checker = FuzzySpellChecker()
        
        # 2. Load the trained Scikit-Learn SVM pipeline safely
        SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.abspath(os.path.join(SCRIPT_DIR, "./models/svm_triage_model.pkl"))

        # 3. Load the clinical matrix to use the rule based engine
        matrix_path = os.path.abspath(os.path.join(SCRIPT_DIR, "data/clinical_matrix.json"))
        with open(matrix_path, "r") as f:
            self.clinical_matrix = json.load(f)
        
        if os.path.exists(model_path):
            self.ml_model = joblib.load(model_path)
            print("Successfully loaded ML Fallback Model (SVM).")
        else:
            self.ml_model = None
            print("WARNING: ML Fallback Model not found at path. Running in Rule-Only mode.")
        print("Unified Engine is live.\n" + "="*40)

    def process_query(self, raw_text):
        # --- HEAD 1: THE RULE-BASED EXTRACTION PIPELINE ---
        
        # 1. Spellcheck the raw text FIRST so the transliteration map can recognize it
        spellchecked = self.spell_checker.correct_text(raw_text)
        
        # 2. Transliterate the clean text to output exact master keys (e.g., 'FEVER', 'CHEST_PAIN')
        normalized = transliterate(spellchecked)
        
        # 3. Tokenize the normalized text (re.findall(r"\w+") captures 'CHEST_PAIN' safely)
        tokens = tokenize(normalized)
        
        # 4. Extract entities using the normalized text
        extracted_syms = extract_symptoms(tokens)
        symptoms = filter_negated_symptoms(normalized, extracted_syms)
        
        # 5. Extract metadata from the normalized text
        severity = extract_severity(normalized)
        duration = extract_duration(normalized)
        
        # Default fallback flag
        processed_by = "Rule_Engine"
        confidence = 0.95  # Exact match rule baseline confidence
        risk_tier = "UNKNOWN"

        # --- MEDICAL DETERMINISTIC RULES (Safety First) ---
        # If the rule engine catches explicit red flags, hardcode the high-risk routing
        symptom_names = [s["symptom"] for s in symptoms]

        if symptom_names: # Only run rules if we extracted at least one symptom
            for rule in self.clinical_matrix:
                # 1. Does the patient have ANY symptom required by this rule?
                has_symptom = any(sym in symptom_names for sym in rule["trigger_symptoms"])
                
                # 2. Does the patient's severity match the rule's requirements?
                severity_matches = severity in rule["allowed_severities"]
                
                if has_symptom and severity_matches:
                    risk_tier = rule["target_tier"]
                    # Optionally log the rule_id for debugging
                    # print(f"Triggered Rule: {rule['rule_id']}")
                    break # Stop evaluating once we hit the highest priority match
        
        # --- HEAD 2: THE MACHINE LEARNING FALLBACK ---
        # If rules fail to decide a risk tier, or no explicit symptoms were extracted
        if risk_tier == "UNKNOWN" or not symptoms:
            if self.ml_model is not None:
                # Predict the risk tier using the 88% accuracy SVM
                risk_tier = self.ml_model.predict([spellchecked])[0]
                
                # Extract the exact probability score for the predicted class
                probabilities = self.ml_model.predict_proba([spellchecked])[0]
                class_labels = self.ml_model.classes_
                prob_dict = dict(zip(class_labels, probabilities))
                
                confidence = round(float(prob_dict[risk_tier]), 2)
                processed_by = "ML_Fallback_Model"
            else:
                risk_tier = "CALL_ASHA"  # Total safe fallback if ML is missing
                processed_by = "Hardcoded_Default"
                confidence = 0.50

        # Build standardized JSON response payload
        return {
            "input_text": raw_text,
            "cleaned_text": spellchecked,
            "engine_metadata": {
                "processed_by": processed_by,
                "confidence_score": confidence
            },
            "structured_entities": {
                "symptoms": symptoms,
                "severity": severity if severity else "UNKNOWN",
                "duration_days": duration if duration else "UNKNOWN"
            },
            "final_decision": {
                "risk_tier": risk_tier
            }
        }

TEST_INPUTS = [
    "moochu kashtam ah iruku udane vanga",
    "enaku kaishal matrum severe nennju valii",
    "thalavali illa aana varuthu pola iruku",
    "enaku romba vithyasama iruku udambu sugam illa",
    "திடீர்னு மயக்கம் போட்டு விழுந்துட்டாரு",
    
    # --- STAGE-SPECIFIC PIPELINE CHECKS ---
    "kaishal matrum severe nennju valii", # Spellcheck check: 'kaishal' -> 'kaichal', 'nennju valii' -> 'nenju vali'
    "enaku thalavali illa paravala",       # Negation check: 'thalavali illa' should wipe out the headache entity
    "enaku romba vithyasama iruku sugam illa", # Pure ML Fallback check: No explicit keywords mapped to rules
    
    # --- CLINICAL SPACE CATEGORY CHECKS ---
    "நெஞ்சு வலிக்கிறது கை மரத்துபோகுது",   # Category 1: Cardiac / Pure Tamil (ER_NOW)
    "moochu vida kashtam ah iruku udane vanga", # Category 2: Respiratory / Tanglish (ER_NOW)
    "vithiyaasama pesuraaru thidirnu mayakkam", # Category 3: Neurological (Stroke/Altered Mental State)
    "romba raththa vaandhi varuthu nikaama", # Category 4: Gastrointestinal Severe (Bleeding)
    "vailthuvalli light ah iruku paravala",  # Category 5: Gastrointestinal Mild / Typo (HOME_CARE)
    "rendu naala kaichal romba adikuthu",   # Category 6: Systemic Infection (CLINIC_24H)
    "intha mathirai eppo saapidanum solunga", # Category 7: Pharmacy / Medication Queries (CALL_ASHA)
    "kaal virul adichu raththam varuthu katti", # Category 8: Trauma / Wounds
    "garbhamaga irukiraal ippo romba discomfort", # Category 9: OBGYN / Pregnancy Concerns
    "kannu romba sivapaagi eriyuthu light ah", # Category 10: Ophthalmology / Eye Symptoms
    "kulandhai ku romba kaichal vaandhi adikuthu", # Category 11: Pediatrics
    "light ah tholai arippu matrum daddhu daddha" # Category 12: Dermatology / Rashes
]

# --- Interactive Local Testing Loop ---
if __name__ == "__main__":
    engine = UnifiedTriageEngine()
    
    for user_input in TEST_INPUTS:
    # print("Type 'exit' to quit the testing loop.")
    # while True:
        # user_input = input("\nEnter patient symptoms: ")
        if user_input.lower() == 'exit':
            break
            
        result = engine.process_query(user_input)
        print(json.dumps(result, indent=4, ensure_ascii=False))