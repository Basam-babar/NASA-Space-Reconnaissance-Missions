class oRbiTCaLc_funCtionAnAlyZer_FunctionAnalyzer:
    def __init__(self, domain, codomain, mapping):
        self.domain = domain
        self.codomain = codomain
        self.mapping = mapping

    def is_injective(self):
        seen = set()
        for x in self.domain:
            y = self.mapping.get(x)
            if y in seen: 
                return False
            seen.add(y)
        return True

    def is_surjective(self):
        outputs = {self.mapping.get(x) for x in self.domain}
        return len(outputs) == len(self.codomain)
    
    def is_bijective(self):
        return self.is_injective() and self.is_surjective()