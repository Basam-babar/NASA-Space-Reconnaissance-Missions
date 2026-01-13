class LogicNode:
    def evaluate(self, ctx): 
        raise NotImplementedError

class VarNode(LogicNode):
    def __init__(self, n): 
        self.n = n
    def evaluate(self, ctx): 
        return ctx.get(self.n, False)

class NotNode(LogicNode):
    def __init__(self, c): 
        self.c = c
    def evaluate(self, ctx): 
        return not self.c.evaluate(ctx)

class BinNode(LogicNode):
    def __init__(self, l, r, op): 
        self.l, self.r, self.op = l, r, op
    def evaluate(self, ctx):
        l, r = self.l.evaluate(ctx), self.r.evaluate(ctx)
        if self.op == 'AND': 
            return l and r
        if self.op == 'OR': 
            return l or r
        if self.op == 'IMPLIES': 
            return (not l) or r
        return False

class oRbiTCaLc_loGicEnGine_LogicEngine:
    def __init__(self, expr: str):
        self.tokens = expr.replace('(', ' ( ').replace(')', ' ) ').split()
        self.pos = 0
        self.ast = self._parse_expr()

    def _consume(self): 
        self.pos += 1
    
    def _curr(self): 
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def _parse_expr(self):
        node = self._parse_term()
        while self._curr() in ('OR', 'IMPLIES'):
            op = self._curr()
            self._consume()
            node = BinNode(node, self._parse_term(), op)
        return node

    def _parse_term(self):
        node = self._parse_fact()
        while self._curr() == 'AND':
            self._consume()
            node = BinNode(node, self._parse_fact(), 'AND')
        return node

    def _parse_fact(self):
        t = self._curr()
        if t == 'NOT':
            self._consume()
            return NotNode(self._parse_fact())
        elif t == '(':
            self._consume()
            n = self._parse_expr()
            self._consume()
            return n
        else:
            self._consume()
            return VarNode(t)

    def evaluate(self, ctx): 
        return self.ast.evaluate(ctx)
    
    def get_variables(self):
        v = set()
        def r(n):
            if isinstance(n, VarNode): 
                v.add(n.n)
            elif isinstance(n, BinNode): 
                r(n.l)
                r(n.r)
            elif isinstance(n, NotNode): 
                r(n.c)
        r(self.ast)
        return sorted(list(v))