import itertools

class oRbiTCaLc_truThTaBleGen_TruthTable:
    def __init__(self, expr, engine):
        self.engine = engine
        self.vars = engine.get_variables()

    def oRbiTCaLc_truThTaBleGen_generate_table(self):
        table = []
        for combo in itertools.product([True, False], repeat=len(self.vars)):
            ctx = dict(zip(self.vars, combo))
            res = self.engine.evaluate(ctx)
            ctx['RESULT'] = res
            table.append(ctx)
        return table