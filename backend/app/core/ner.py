import spacy

# load once globally
nlp = spacy.load("en_core_web_sm")

MEDICAL_TERMS = [
    "fever", "bp", "blood pressure",
    "sugar", "diabetes", "heart rate",
    "pulse", "oxygen", "spo2"
]

def extract_entities(text: str):
    doc = nlp(text)

    entities = [ent.text.lower() for ent in doc.ents]

    # Rule-based medical detection
    for term in MEDICAL_TERMS:
        if term in text.lower():
            entities.append(term)

    return list(set(entities))