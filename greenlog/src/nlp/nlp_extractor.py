import spacy
from spacy.matcher import Matcher
import re

class NLPExtractor:
    def __init__(self, model_name="en_core_web_sm"):
        """
        Initializes the spaCy model.
        """
        try:
            self.nlp = spacy.load(model_name)
        except OSError:
            # Fallback if model not downloaded
            import subprocess
            subprocess.run(["python", "-m", "spacy", "download", model_name])
            self.nlp = spacy.load(model_name)
        
        self.matcher = Matcher(self.nlp.vocab)

    def extract_entities(self, text):
        """
        Extracts entities like ORG, GPE (LOC), and custom patterns for PRODUCT.
        """
        doc = self.nlp(text)
        entities = []
        for ent in doc.ents:
            if ent.label_ in ["ORG", "GPE", "PRODUCT", "LOC"]:
                entities.append({"text": ent.text, "label": ent.label_})
        return entities

    def extract_relations(self, text):
        """
        Simple rule-based relation extraction: [Supplier] -> [Shipped] -> [Material]
        """
        doc = self.nlp(text)
        relations = []
        
        # Look for shipping indicators
        shipping_keywords = ["shipped", "delivered", "from", "to", "carrier", "vendor"]
        
        # This is a placeholder for a more complex relation extraction model
        # Logic: Find ORGs and LOCs and their proximity to PRODUCT/Materials
        orgs = [ent for ent in doc.ents if ent.label_ == "ORG"]
        locs = [ent for ent in doc.ents if ent.label_ == "GPE"]
        
        if orgs and locs:
            for org in orgs:
                for loc in locs:
                    relations.append({
                        "supplier": org.text,
                        "origin": loc.text,
                        "material": "Unspecified Material (Refine NER)",
                        "confidence": 0.7
                    })
        
        return relations

if __name__ == "__main__":
    # extractor = NLPExtractor()
    # text = "Tesla Mining Corp shipped aluminum from Port of Rotterdam."
    # print(extractor.extract_entities(text))
    # print(extractor.extract_relations(text))
    pass
