class misSionConTrol_valiDaTorEnGine_ValidatorEngine:
    def __init__(self):
        self.errors = []

    def validate_network_data(self, data):
        self.errors = []
        
        if not data or 'network' not in data:
            self.errors.append("Missing network key in data")
            return False
        
        network = data['network']
        
        if 'nodes' not in network or not network['nodes']:
            self.errors.append("No nodes in network")
            return False
        
        if 'edges' not in network:
            self.errors.append("No edges in network")
            return False
        
        node_ids = {node['id'] for node in network['nodes'] if 'id' in node}
        
        for edge in network['edges']:
            if 'source' not in edge or 'target' not in edge:
                self.errors.append("Invalid edge: missing source or target")
                continue
            
            if edge['source'] not in node_ids:
                self.errors.append(f"Edge source {edge['source']} not in nodes")
            
            if edge['target'] not in node_ids:
                self.errors.append(f"Edge target {edge['target']} not in nodes")
        
        return len(self.errors) == 0

    def get_errors(self):
        return self.errors

    def clear_errors(self):
        self.errors = []