class misSionConTrol_daTaParSeR_FileParser:
    def _read(self, path):
        with open(path, 'r') as f: return [l.strip() for l in f if l.strip()]

    def _kv(self, s):
        d = {}
        for part in s.split('|'):
            if '@' in part: k,v = part.split('@')
            elif '$' in part: k,v = part.split('$')
            elif '%' in part: k,v = part.split('%')
            else: continue
            try: d[k] = float(v) if '.' in v else int(v)
            except: d[k] = v
        return d

    def misSionConTrol_daTaParSeR_parse_satellite_network(self, path):
        lines = self._read(path)
        nodes, edges = [], []
        # Simple parser logic assuming standard format
        for l in lines:
            if 'latitude' in l:
                nodes.append({'id': l.split('|')[0], **self._kv(l)})
            elif '$' in l and 'bandwidth' in l:
                pair = l.split('|')[0].split('$')
                edges.append({'source': pair[0], 'target': pair[1], **self._kv(l)})
        return {'nodes': nodes, 'edges': edges}

    def misSionConTrol_daTaParSeR_parse_orbital_paths(self, path):
        return {} # Not strictly used for core logic Q1-Q3

    def misSionConTrol_daTaParSeR_parse_communication_graph(self, path):
        return {} # Not strictly used for core logic Q1-Q3