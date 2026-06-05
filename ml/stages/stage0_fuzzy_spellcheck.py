import os
from symspellpy import SymSpell, Verbosity
import re

class FuzzySpellChecker:
    def __init__(self):
        # max_dictionary_edit_distance=2 means it will fix up to 2 typos per word
        self.sym_spell = SymSpell(max_dictionary_edit_distance=2, prefix_length=7)
        
        # Load the custom dictionary we just built
        SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
        dictionary_path = os.path.abspath(os.path.join(SCRIPT_DIR, "../datasets/tanglish_medical_freq.txt"))
        
        # We use UTF-8 to ensure pure Tamil script is read correctly
        self.sym_spell.load_dictionary(dictionary_path, term_index=0, count_index=1, encoding="utf-8")

    def correct_text(self, text):
        """
        Takes raw input text, splits it, corrects misspelled words using Dynamic Edit Distance,
        and returns the clean string.
        """
        words = text.lower().split()
        corrected_words = []
        
        for word in words:
            clean_word = re.sub(r'[^\w\s]', '', word)
            
            # --- DYNAMIC EDIT DISTANCE ---
            # Prevent hallucinations by restricting edits based on word length
            if len(clean_word) < 4:
                dist = 0  # Ignore tiny words (e.g., 'ah', 'ku', 'en')
            elif len(clean_word) <= 6:
                dist = 1  # Conservative edits for medium words (e.g., 'kannu' won't become 'ponnu')
            else:
                dist = 2  # Standard 2-letter typo allowance for long words
                
            suggestions = self.sym_spell.lookup(clean_word, Verbosity.CLOSEST, max_edit_distance=dist)
            
            if suggestions:
                corrected_words.append(suggestions[0].term)
            else:
                corrected_words.append(word)
                
        return " ".join(corrected_words)

# --- Live Test inside the module ---
if __name__ == "__main__":
    spell_checker = FuzzySpellChecker()
    
    # Test with common typos you want to fix
    test_phrases = [
        "enaku kaishal iruku",        # 'kaishal' -> 'kaichal'
        "severe nennju valii",        # 'nennju' -> 'nenju', 'valii' -> 'vali'
        "moochu thinarral"            # 'thinarral' -> 'thinaral'
    ]
    
    for phrase in test_phrases:
        corrected = spell_checker.correct_text(phrase)
        print(f"Original: '{phrase}' -> Corrected: '{corrected}'")