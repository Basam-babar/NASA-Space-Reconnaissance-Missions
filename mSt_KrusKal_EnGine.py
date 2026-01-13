class sPaCeNeT_mStKrusKalEnGine_KruskalsAlgorithm:
    def __init__(self, graph): 
        self.graph = graph

    def sPaCeNeT_mStKrusKalEnGine_find_mst(self):
        edges = sorted(self.graph.get_edges(), key=lambda x: x[2])
        vertices_list = list(self.graph.vertices)
        parent = {v: v for v in vertices_list}
        
        def find(i):
            if parent[i] != i: 
                parent[i] = find(parent[i])
            return parent[i]
        
        def union(i, j): 
            parent[find(i)] = find(j)

        mst = []
        cost = 0
        for u, v, w in edges:
            if find(u) != find(v):
                union(u, v)
                mst.append((u, v, w))
                cost += w
        return {'edges': mst, 'total_cost': cost}