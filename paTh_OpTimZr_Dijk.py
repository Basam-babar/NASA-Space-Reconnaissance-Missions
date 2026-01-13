class sPaCeNeT_paThOpTimZr_DijkstraEngine:
    def __init__(self, graph): 
        self.graph = graph

    def sPaCeNeT_paThOpTimZr_find_shortest_path(self, start, end):
        dists = {v: float('inf') for v in self.graph.vertices}
        dists[start] = 0
        prev = {v: None for v in self.graph.vertices}
        unvisited = list(self.graph.vertices)

        while unvisited:
            u = min(unvisited, key=lambda node: dists[node])
            if u == end or dists[u] == float('inf'): 
                break
            unvisited.remove(u)
            
            for v in self.graph.get_neighbors(u):
                alt = dists[u] + self.graph.get_weight(u, v)
                if alt < dists[v]:
                    dists[v] = alt
                    prev[v] = u
        
        path = []
        curr = end
        if dists[end] != float('inf'):
            while curr: 
                path.insert(0, curr)
                curr = prev[curr]
            
        return {'path': path, 'cost': dists[end]}