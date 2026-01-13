class oRbiTCaLc_comBoGenEraTor_Combinatorics:
    def oRbiTCaLc_comBoGenEraTor_permutations(self, el):
        if len(el) == 0: 
            return [[]]
        return [p[:i] + [el[0]] + p[i:] for p in self.oRbiTCaLc_comBoGenEraTor_permutations(el[1:]) for i in range(len(p)+1)]
    
    def oRbiTCaLc_comBoGenEraTor_combinations(self, el, r):
        if r == 0:
            return [[]]
        if len(el) == 0:
            return []
        return [el[0:1] + combo for combo in self.oRbiTCaLc_comBoGenEraTor_combinations(el[1:], r-1)] + self.oRbiTCaLc_comBoGenEraTor_combinations(el[1:], r)