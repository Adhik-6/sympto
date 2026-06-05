from data.icd_map import ICD_MAP


def extract_symptoms(tokens):
    results = []

    for token in tokens:
        if token in ICD_MAP:
            results.append({
                "symptom": token,
                "icd": ICD_MAP[token]
            })

    return results