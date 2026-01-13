class sPaCeNeT_gRaphAnlyZr_GraphAnalyzer:
    def __init__(self, graph): 
        self.graph = graph

    def sPaCeNeT_gRaphAnlyZr_is_directed(self): 
        return self.graph.is_directed

    def _bfs_from(self, start):
        visited = {start}
        q = [start]
        while q:
            curr = q.pop(0)
            for n in self.graph.get_neighbors(curr):
                if n not in visited:
                    visited.add(n)
                    q.append(n)
        return visited

    def sPaCeNeT_gRaphAnlyZr_check_strong_connectivity(self):
        verts = list(self.graph.vertices)
        if not verts: 
            return True
        
        if not self.graph.is_directed:
            visited = self._bfs_from(verts[0])
            return len(visited) == len(verts)
        else:
            for start in verts:
                visited = self._bfs_from(start)
                if len(visited) != len(verts):
                    return False
            return True