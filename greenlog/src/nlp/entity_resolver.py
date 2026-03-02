from difflib import SequenceMatcher

class EntityResolver:
    def __init__(self, threshold=0.85):
        self.threshold = threshold

    def similarity(self, a, b):
        return SequenceMatcher(None, a.lower(), b.lower()).ratio()

    def merge_entities(self, entity_list):
        """
        Groups similar entities and returns a map of {original: resolved}.
        """
        resolved_map = {}
        unique_entities = []

        for entity in entity_list:
            found = False
            for unique in unique_entities:
                if self.similarity(entity, unique) >= self.threshold:
                    resolved_map[entity] = unique
                    found = True
                    break
            
            if not found:
                unique_entities.append(entity)
                resolved_map[entity] = entity
                
        return resolved_map

if __name__ == "__main__":
    # resolver = EntityResolver()
    # names = ["Tesla Mining Corp", "Tesla Mining Ltd", "SpaceX", "Tesla Mining"]
    # print(resolver.merge_entities(names))
    pass
