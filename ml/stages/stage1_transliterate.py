from data.transliteration_map import TRANSLITERATION_MAP
import re

# Quick update for your stage1_transliterate.py
def transliterate(text):
    text = text.lower()
    
    # Sort keys by length, descending, so longer phrases are replaced first
    sorted_phrases = sorted(TRANSLITERATION_MAP.keys(), key=len, reverse=True)

    for phrase in sorted_phrases:
        canonical = TRANSLITERATION_MAP[phrase]
        # Adding word boundaries \b prevents replacing parts of words
        text = re.sub(rf'\b{phrase}\b', canonical, text)

    return text