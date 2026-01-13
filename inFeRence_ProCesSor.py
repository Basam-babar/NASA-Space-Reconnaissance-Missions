class oRbiTCaLc_inFeRenceProCesSor_Inference:
    def __init__(self, premises, conclusion):
        self.premises = premises
        self.conclusion = conclusion

    def oRbiTCaLc_inFeRenceProCesSor_is_valid_inference(self):
        from oRbiT_CalC.loGic_EnGine import oRbiTCaLc_loGicEnGine_LogicEngine
        from oRbiT_CalC.truTh_TaBle_Gen import oRbiTCaLc_truThTaBleGen_TruthTable
        
        if not self.premises: 
            expr = self.conclusion
        else: 
            expr = f"( ( {' ) AND ( '.join(self.premises)} ) IMPLIES ( {self.conclusion} ) )"
        
        eng = oRbiTCaLc_loGicEnGine_LogicEngine(expr)
        tbl = oRbiTCaLc_truThTaBleGen_TruthTable(expr, eng).oRbiTCaLc_truThTaBleGen_generate_table()
        
        for row in tbl:
            if not row['RESULT']: 
                return False
        return True