class misSionConTrol_daTaParSeR_FileParser:
    def _read(self, path):
        try:
            with open(path, 'r') as f: 
                return [l.strip() for l in f if l.strip()]
        except FileNotFoundError:
            print(f"Warning: File not found: {path}")
            return []

    def _kv(self, s):
        d = {}
        for part in s.split('|'):
            k = None
            v = None
            if '@' in part: 
                parts = part.split('@', 1)
                k, v = parts[0].strip(), parts[1].strip()
            elif '$' in part: 
                parts = part.split('$', 1)
                k, v = parts[0].strip(), parts[1].strip()
            elif '%' in part: 
                parts = part.split('%', 1)
                k, v = parts[0].strip(), parts[1].strip()
            
            if k is not None and v is not None:
                try: 
                    d[k] = float(v) if '.' in v else int(v)
                except: 
                    d[k] = v
        return d

    def misSionConTrol_daTaParSeR_parse_satellite_network(self, path):
        lines = self._read(path)
        if not lines:
            return {'nodes': [], 'edges': []}
        
        nodes, edges = [], []
        in_nodes = False
        in_edges = False
        
        for l in lines:
            if '<NODE_DATA>' in l:
                in_nodes = True
                in_edges = False
                continue
            elif '<EDGE_DATA>' in l:
                in_nodes = False
                in_edges = True
                continue
            elif l.startswith('<') or l.startswith('</'):
                continue
            
            if in_nodes and '|' in l:
                try:
                    if not l.startswith('SAT'):
                        continue
                    node_id = l.split('|')[0].strip()
                    if node_id and node_id.startswith('SAT'):
                        nodes.append({'id': node_id, **self._kv(l)})
                except:
                    pass
            
            elif in_edges and '$' in l:
                try:
                    parts = l.split('|')
                    if '$' in parts[0]:
                        pair = parts[0].split('$')
                        source = pair[0].strip()
                        target = pair[1].strip()
                        if source.startswith('SAT') and target.startswith('SAT'):
                            edges.append({'source': source, 'target': target, **self._kv(l)})
                except:
                    pass
        
        return {'nodes': nodes, 'edges': edges}

    def misSionConTrol_daTaParSeR_parse_orbital_paths(self, path):
        return {'paths': []}

    def misSionConTrol_daTaParSeR_parse_communication_graph(self, path):
        lines = self._read(path)
        if not lines:
            return {'adjacency_list': {}, 'adjacency_matrix': []}
        
        adj_list = {}
        adj_matrix = []
        in_list = False
        in_matrix = False
        matrix_size = 0
        
        for l in lines:
            if 'ADJACENCY_LIST' in l:
                in_list = True
                in_matrix = False
                continue
            elif 'ADJACENCY_MATRIX' in l:
                in_list = False
                in_matrix = True
                continue
            elif l.startswith('<') or l.startswith('</'):
                continue
            
            if in_list and ':' in l and not l.startswith('graph'):
                try:
                    parts = l.split(':')
                    node = parts[0].strip()
                    neighbors = [n.strip() for n in parts[1].split(',')]
                    adj_list[node] = neighbors
                except:
                    pass
            
            elif in_matrix:
                try:
                    if l.isdigit() and matrix_size == 0:
                        matrix_size = int(l)
                    elif ',' in l:
                        row = [int(x.strip()) for x in l.split(',')]
                        adj_matrix.append(row)
                except:
                    pass
        
        return {
            'adjacency_list': adj_list,
            'adjacency_matrix': adj_matrix,
            'matrix_size': matrix_size
        }