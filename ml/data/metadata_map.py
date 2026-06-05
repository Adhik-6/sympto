# data/metadata_maps.py

INTENSIFIERS = {
    # Tamil
    "ரொம்ப": "HIGH",
    "அதிகம்": "HIGH",
    "மிகவும்": "HIGH",
    "கொஞ்சம்": "LOW",
    
    # English
    "severe": "HIGH",
    "very": "HIGH",
    "high": "HIGH",
    "heavy": "HIGH",
    "medium": "MEDIUM",
    "average": "MEDIUM",
    "moderate": "MEDIUM",
    "mild": "LOW",
    "light": "LOW",
    "lite": "LOW",
    "low": "LOW",
    "little": "LOW",

    # Tanglish
    "romba": "HIGH",
    "neraya": "HIGH",
    "migavum": "HIGH",
    "konjam": "LOW",
    "kamiya": "LOW",
    "sumaara": "MEDIUM",
    "light": "LOW",
    "lite": "LOW",  
    
}

NUMBER_MAP = {
    "1": 1, "oru": 1, "onu": 1, "one": 1, "ஒரு": 1,
    "2": 2, "rendu": 2, "irandu": 2, "erandu": 2, "two": 2, "இரண்டு": 2,
    "3": 3, "moonu": 3, "moondru": 3, "three": 3, "மூன்று": 3,
    "4": 4, "naalu": 4, "naangu": 4, "four": 4, "நான்கு": 4,
    "5": 5, "aindhu": 5, "anju": 5, "five": 5, "ஐந்து": 5,
    "6": 6, "aaru": 6, "six": 6, "ஆறு": 6,
    "7": 7, "elu": 7, "seven": 7, "ஏழு": 7,
    "8": 8, "ettu": 8, "eight": 8, "எட்டு": 8,
    "9": 9, "onpathu": 9, "onbathu": 9, "ombodhu": 9, "nine": 9, "ஒன்பது": 9,
    "10": 10, "pathu": 10, "ten": 10, "பத்து": 10
}

TIME_UNITS = [
    "naala", "naal", "days", "day", "vaaram", "weeks", "week", "months", "month",
    "நாள்", "நாளாக", "நாட்களாக", "வாரம்", "வாரமாக", "வாரங்களாக", "மாதம்", "மாதமாக", "மாதங்களாக"
]

NEGATION_WORDS = [
    "illa", "illai", "illay", "kudaiyathu", "ella",
    "not have", "never have", "don't have", "do not have",
    "இல்லை", "இல்ல"
]