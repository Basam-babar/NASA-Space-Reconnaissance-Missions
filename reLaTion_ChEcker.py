from typing import Any, Set, Tuple
from oRbiT_CalC.seT_OpEraTions import oRbiTCaLc_seTOpS_CustomSet

class oRbiTCaLc_reLaTiOnChEk_RelationChecker:
    def __init__(self, base_set: oRbiTCaLc_seTOpS_CustomSet, relation_pairs: Set[Tuple[Any, Any]]) -> None:
        self.base_set = base_set
        self.relation = relation_pairs

    def oRbiTCaLc_reLaTiOnChEk_is_reflexive(self) -> bool:
        for element in self.base_set:
            if (element, element) not in self.relation: 
                return False
        return True

    def oRbiTCaLc_reLaTiOnChEk_is_symmetric(self) -> bool:
        for a, b in self.relation:
            if (b, a) not in self.relation: 
                return False
        return True

    def oRbiTCaLc_reLaTiOnChEk_is_transitive(self) -> bool:
        for a, b in self.relation:
            for c in self.base_set:
                if (b, c) in self.relation and (a, c) not in self.relation: 
                    return False
        return True

    def oRbiTCaLc_reLaTiOnChEk_compute_equivalence_classes(self):
        if not (self.oRbiTCaLc_reLaTiOnChEk_is_reflexive() and self.oRbiTCaLc_reLaTiOnChEk_is_symmetric() and self.oRbiTCaLc_reLaTiOnChEk_is_transitive()):
            return []
        visited = set()
        classes = []
        for a in self.base_set:
            if a not in visited:
                new_class = [x for x in self.base_set if (a, x) in self.relation]
                classes.append(new_class)
                visited.update(new_class)
        return classes