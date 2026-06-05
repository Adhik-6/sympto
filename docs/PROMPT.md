
## Description
These prompts are used to generate a balanced synthetic data where:
- Total rows = 8000
- Each Risk Tier = 2000
- Each Risk Tier must be compromised of:
   - 40% Standard sentences
   - 25% Spelling errors/Typos
   - 15% Short fragments
   - 20% Negations/Context
- At the end of the "Task:" in each prompt add the sentence from each round of the "Context Rotation Method" mentioned below.
- After doing all these, make sure to clean the dataset because of duplicate value, same symptom_text having different risk_tier, etc.

Heirarchy of LLMs suitable for the job:
1. Grok
2. Gemini
3. Claude

### TODO


---

### Context Rotation Method

#### Round 1 (Rows 1 - 2,400): The Baseline

* Use the 12 prompts exactly as they are written above.

#### Round 2 (Rows 2,401 - 4,800): Pediatrics & Maternal

* Focus entirely on babies, young children, and pregnant women. Use words related to kids crying, pregnancy, breast-feeding, and child fevers.

#### Round 3 (Rows 4,801 - 7,200): Elderly & Chronic

* Focus entirely on elderly patients (thatha/paati). Include mentions of existing issues like BP, sugar, joint pains, and age-related weakness.

#### Round 4 (Rows 7,201 - 8,000+): Monsoon & Farm Workers

* Focus on monsoon diseases (dengue, malaria) and farm/agricultural labor issues (snake bites, pesticide exposure, working in the rain).



### 🚨 Risk Tier 1: ER_NOW (Immediate Emergency)

#### **Prompt 1: ER_NOW (Tanglish)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `ER_NOW` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in "Tanglish" (Tamil spoken language written in English alphabet) mixed with basic English words. DO NOT output Tamil script.
2. Vocabulary: Use rural/colloquial slang (e.g., "juram", "kaichal", "mayakkam").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown, no explanations.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos (e.g., "kachal", "mhoochu kashdum").
   - 15% Short fragments (e.g., "severe chestpain", "mayakkam").
   - 20% Negations/Context (e.g., "fever illa aana moochu vida mudila").
5. Medical Logic for ER_NOW: Ensure symptoms warrant an immediate emergency (severe chest pain, breathing difficulty, fainting, continuous vomiting).
6. The "Storytelling" Rule: For the longer sentences, write them as rambling WhatsApp messages. Start sentences with family members ("enga appaku", "en pondatiku", "en veetukararukku"). Include conversational fillers and timeframes ("nethu rathiri irundhu", "ippo dhaan sudden ah", "udane vanga").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
enga appaku sudden ah moochu vida mudiyala udane vanga,ER_NOW
3 days ah severe nenju vali,ER_NOW
en veetukararukku mayakkam pottu vizhunthutanga,ER_NOW
fever illa ana en pondatiku nenju romba valikithu nethu rathiri irundhu,ER_NOW

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

#### **Prompt 2: ER_NOW (Pure Tamil Script)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `ER_NOW` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in pure Tamil script (தமிழ்). Do NOT use formal/textbook Tamil. Use how rural people actually type/speak.
2. Vocabulary: Use rural/colloquial slang (e.g., "ஜுரம்", "நெஞ்சு வலி", "மயக்கம்").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown, no explanations.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos in Tamil script.
   - 15% Short fragments (e.g., "நெஞ்சு வலி", "மூச்சு திணறல்").
   - 20% Negations/Context.
5. Medical Logic for ER_NOW: Ensure symptoms warrant an immediate emergency (severe chest pain, breathing difficulty, fainting, continuous vomiting).
6. The "Storytelling" Rule: For the longer sentences, write them as rambling WhatsApp messages. Start sentences with family members ("எங்க அப்பாக்கு", "என் பொண்டாட்டிக்கு", "வீட்டுக்காரருக்கு"). Include conversational fillers ("நேத்து ராத்திரி இருந்து", "திடீர்னு").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
எங்க அப்பாக்கு மூச்சு விட ரொம்ப கஷ்டமா இருக்கு உடனே வாங்க,ER_NOW
நெஞ்சு வலி அதிகமா இருக்கு,ER_NOW
என் வீட்டுக்காரர் திடீர்னு மயக்கம் போட்டு விழுந்துட்டாரு,ER_NOW
காய்ச்சல் இல்லை ஆனா என் பையனுக்கு மூச்சு விட முடியல,ER_NOW

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

#### **Prompt 3: ER_NOW (Pure English)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `ER_NOW` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in English, simulating how users or basic clinic staff might document cases. 
2. Vocabulary: Keep it practical and slightly informal (e.g., "chest pain", "can't breathe", "fainted").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown, no explanations.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos (e.g., "cheast pain", "breating problem").
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for ER_NOW: Ensure symptoms warrant an immediate emergency (severe chest pain, breathing difficulty, fainting, continuous vomiting).
6. The "Storytelling" Rule: For the longer sentences, write them as conversational messages. Start sentences with family members ("my father", "my husband", "the baby"). Include conversational fillers ("since yesterday night", "suddenly", "please come fast").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
my father suddenly cannot breathe please come fast,ER_NOW
severe chest pain for 3 days,ER_NOW
my husband fainted suddenly while eating,ER_NOW
no fever but the baby is not breathing properly since morning,ER_NOW

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

---

### 🏥 Risk Tier 2: CLINIC_24H (Urgent, but not life-threatening)

#### **Prompt 4: CLINIC_24H (Tanglish)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `CLINIC_24H` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in "Tanglish". DO NOT output Tamil script.
2. Vocabulary: Use rural/colloquial slang (e.g., "vayithu pokku", "juram", "thala vali").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos.
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for CLINIC_24H: Symptoms requiring a doctor within 24 hours (e.g., high fever for 2 days, severe stomach pain, continuous diarrhea, mild cuts).
6. The "Storytelling" Rule: For the longer sentences, write them as rambling WhatsApp messages. Start sentences with family members ("enga ammaku", "en payyanuku"). Include conversational fillers ("marundhu saptum kekala", "eppo varanum").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
en payyanuku rendu naala nalla kaichal marundhu saptum kekala,CLINIC_24H
vayiru vali and loose motion,CLINIC_24H
enga ammaku kaiyila ratham varuthu cut aagiduchu eppo varanum,CLINIC_24H
moochu kashtam illa but enga appaku high fever,CLINIC_24H

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

#### **Prompt 5: CLINIC_24H (Pure Tamil Script)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `CLINIC_24H` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in pure Tamil script (தமிழ்). Colloquial rural language only.
2. Vocabulary: Use rural/colloquial slang (e.g., "வயிறு வலி", "ஜுரம்", "தலை வலி").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos.
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for CLINIC_24H: Symptoms requiring a doctor within 24 hours (e.g., high fever for 2 days, severe stomach pain, continuous diarrhea).
6. The "Storytelling" Rule: For the longer sentences, write them as rambling WhatsApp messages. Start sentences with family members ("எங்க அம்மாவுக்கு", "என் பையனுக்கு"). Include conversational fillers ("மருந்து கொடுத்தும் கேக்கல").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
என் பையனுக்கு ரெண்டு நாளா நல்ல காய்ச்சல் மாத்திரை போட்டும் கேக்கல,CLINIC_24H
வயிற்று போக்கு அதிகமா இருக்கு,CLINIC_24H
நெஞ்சு வலி இல்லை ஆனா பாப்பாக்கு வயிறு வலிக்குது,CLINIC_24H

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

#### **Prompt 6: CLINIC_24H (Pure English)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `CLINIC_24H` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in English.
2. Vocabulary: Use practical and slightly informal language (e.g., "stomach ache", "high fever", "loose motion").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos.
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for CLINIC_24H: Symptoms requiring a doctor within 24 hours.
6. The "Storytelling" Rule: Start sentences with family members ("my son", "my wife"). Include conversational fillers ("we tried medicine but", "what should we do").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
my son has fever for 2 days and vomiting what to do,CLINIC_24H
severe stomach ache since morning,CLINIC_24H
my wife has no chest pain but continuous loose motion since yesterday,CLINIC_24H

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

---

### 🏠 Risk Tier 3: HOME_CARE (Mild illness, rest at home)

#### **Prompt 7: HOME_CARE (Tanglish)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `HOME_CARE` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in "Tanglish". DO NOT output Tamil script.
2. Vocabulary: Use rural/colloquial slang (e.g., "salli paravaala", "thala vali", "odambu valikithu").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos.
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for HOME_CARE: Mild, manageable symptoms (e.g., light cold, mild headache, slight body pain).
6. The "Storytelling" Rule: For the longer sentences, write them as rambling WhatsApp messages. Start sentences with family members ("en pondatiku", "pappa ku"). Include conversational fillers ("saadharana dhaan", "veetula marundhu saptu pakalam").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
en pondatiku rendu naala saadharana salli paravaala,HOME_CARE
light ah thala vali,HOME_CARE
enga appaku fever illa aana odambu valikithu nethu irundhu,HOME_CARE
oru pappa-ku nethu rathiri irundhu irumal veetula marundhu saptu pakalam,HOME_CARE

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

#### **Prompt 8: HOME_CARE (Pure Tamil Script)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `HOME_CARE` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in pure Tamil script (தமிழ்). Colloquial rural language only.
2. Vocabulary: Use rural/colloquial slang (e.g., "சல்லி பரவால", "தலை வலி", "உடம்பு வலிக்குது").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos.
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for HOME_CARE: Mild, manageable symptoms.
6. The "Storytelling" Rule: Start sentences with family members ("என் பொண்டாட்டிக்கு", "எங்க அப்பாக்கு"). Include conversational fillers ("வீட்டு வைத்தியம் பாக்கலாமா", "சாதாரணமா தான்").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
என் பொண்டாட்டிக்கு கொஞ்சம் சளி பிடிச்சிருக்கு வீட்டு வைத்தியம் பாக்கலாமா,HOME_CARE
லைட்டா தலை வலி,HOME_CARE
எங்க அப்பாக்கு காய்ச்சல் இல்லை ஆனா நேத்துல இருந்து உடம்பு வலிக்குது,HOME_CARE

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

#### **Prompt 9: HOME_CARE (Pure English)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `HOME_CARE` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in English.
2. Vocabulary: Use practical and slightly informal language (e.g., "mild cold", "light headache", "body ache").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos.
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for HOME_CARE: Mild, manageable symptoms.
6. The "Storytelling" Rule: Start sentences with family members ("my daughter", "my father"). Include conversational fillers ("we gave her syrup", "after farm work").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
my daughter has a mild cold and cough we gave her syrup,HOME_CARE
light headache since morning,HOME_CARE
my father has no fever just body ache after farm work,HOME_CARE

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

---

### 📞 Risk Tier 4: CALL_ASHA (Queries, minor doubts, non-medical)

#### **Prompt 10: CALL_ASHA (Tanglish)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `CALL_ASHA` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in "Tanglish". DO NOT output Tamil script.
2. Vocabulary: Use rural/colloquial slang (e.g., "salli paravaala", "thala vali", "odambu valikithu").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos.
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for CALL_ASHA: Non-urgent queries (e.g., medication doubts, asking for supplements, baby vaccination dates).
6. The "Storytelling" Rule: Start sentences with family members ("enga ammaku", "baby ku"). Include conversational fillers ("konjam sollunga", "venum").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
enga ammaku intha tablet epo poda num nu konjam sollunga,CALL_ASHA
baby ku oosi poda date epo,CALL_ASHA
enaku fever illa aana romba asathiya iruku iron mathirai venum,CALL_ASHA

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

#### **Prompt 11: CALL_ASHA (Pure Tamil Script)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `CALL_ASHA` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in pure Tamil script (தமிழ்). Colloquial rural language only.
2. Vocabulary: Use rural/colloquial slang (e.g., "எங்க அம்மாவுக்கு", "பாப்பாக்கு"). Include conversational fillers ("கொஞ்சம் சொல்லுங்க", "வேணும்").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos.
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for CALL_ASHA: Non-urgent queries.
6. The "Storytelling" Rule: Start sentences with family members ("எங்க அம்மாவுக்கு", "பாப்பாக்கு"). Include conversational fillers ("கொஞ்சம் சொல்லுங்க", "மாத்திரை வேணும்").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
எங்க அம்மாவுக்கு இந்த மாத்திரை எப்போ போடணும்னு கொஞ்சம் சொல்லுங்க,CALL_ASHA
பாப்பாக்கு ஊசி போடுற தேதி எப்போ,CALL_ASHA
எனக்கு ரொம்ப சோர்வா இருக்கு சத்து மாத்திரை வேணும்,CALL_ASHA

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```

#### **Prompt 12: CALL_ASHA (Pure English)**

```text

System Context: You are generating training data for a medical triage NLP engine used by ASHA workers in rural Tamil Nadu.
Task: I need 200 rows of synthetic data for the `CALL_ASHA` risk tier.

Rules for the Text:
1. Language: Write STRICTLY in English.
2. Vocabulary: Use practical and slightly informal language (e.g., "my mother", "the baby"). Include conversational fillers ("can you bring them", "when should").
3. Format: Output ONLY a raw CSV block with headers `symptom_text,risk_tier`. No markdown.
4. Variations Distribution:
   - 40% Standard sentences.
   - 25% Spelling errors/Typos.
   - 15% Short fragments.
   - 20% Negations/Context.
5. Medical Logic for CALL_ASHA: Non-urgent queries.
6. The "Storytelling" Rule: Start sentences with family members ("my mother", "my baby"). Include conversational fillers ("can you bring them", "when should").
7. Don't write a program to complete this task. Write it by yourself.

Example Seed Data to mimic:
when should my mother take this tablet,CALL_ASHA
i need iron supplements for tiredness can you bring them,CALL_ASHA
when is the next vaccination date for my baby,CALL_ASHA

Generate 200 rows now. Don't panic. Don't hallucinate. Don't repeat rows.

```