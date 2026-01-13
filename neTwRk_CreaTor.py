from oRbiT_CalC.seT_OpEraTions import oRbiTCaLc_seTOpS_CustomSet

class sPaCeNeT_neTwRkCrE_GraphCreator:
    def __init__(self, vertices: oRbiTCaLc_seTOpS_CustomSet, is_directed: bool = False):
        self.vertices = vertices
        self.adj = {v: {} for v in vertices}
        self.is_directed = is_directed

    def add_edge(self, u, v, w=1):
        self.adj[u][v] = w
        if not self.is_directed:
            self.adj[v][u] = w

    def get_neighbors(self, u): 
        return list(self.adj.get(u, {}).keys())
    
    def get_weight(self, u, v): 
        return self.adj.get(u, {}).get(v, float('inf'))
    
    def get_edges(self):
        edges = []
        seen = set()
        for u in self.adj:
            for v, w in self.adj[u].items():
                if self.is_directed:
                    edges.append((u, v, w))
                else:
                    if (v, u) not in seen:
                        edges.append((u, v, w))
                        seen.add((u, v))
        return edges