class misSionConTrol_queRyExeCuTor_QueryExecutor:
    def __init__(self, integrator): 
        self.integrator = integrator

    def execute_q1(self):
        an = self.integrator.get_q1()
        result = {
            'directed': an.sPaCeNeT_gRaphAnlyZr_is_directed(), 
            'connected': an.sPaCeNeT_gRaphAnlyZr_check_strong_connectivity()
        }
        return result

    def execute_q2(self):
        from oRbiT_CalC.reLaTion_ChEcker import oRbiTCaLc_reLaTiOnChEk_RelationChecker
        from oRbiT_CalC.seT_OpEraTions import oRbiTCaLc_seTOpS_CustomSet
        
        edges = set((u, v) for u, v, w in self.integrator.get_graph_edges())
        base = self.integrator.get_q2_set()
        
        sat_list = list(base)
        
        set_a = oRbiTCaLc_seTOpS_CustomSet(sat_list)
        set_b = oRbiTCaLc_seTOpS_CustomSet([sat_list[0]])
        
        union_set = set_a + set_b
        union_result = list(union_set) + [sat_list[0]]
        
        for x in base: 
            edges.add((x, x))
        
        chk = oRbiTCaLc_reLaTiOnChEk_RelationChecker(base, edges)
        return {
            'reflexive': chk.oRbiTCaLc_reLaTiOnChEk_is_reflexive(), 
            'symmetric': chk.oRbiTCaLc_reLaTiOnChEk_is_symmetric(), 
            'transitive': chk.oRbiTCaLc_reLaTiOnChEk_is_transitive(),
            'set_union': union_result
        }

    def execute_q3(self):
        from oRbiT_CalC.inFeRence_ProCesSor import oRbiTCaLc_inFeRenceProCesSor_Inference
        
        base = self.integrator.get_q2_set()
        sats = list(base)
        
        if len(sats) < 2:
            return {
                'path_cost': float('inf'), 
                'mst_cost': 0, 
                'logic_valid': False,
                'dijkstra_path': [],
                'dijkstra_cost': float('inf')
            }
        
        start_sat = sats[0]
        end_sat = sats[-1]
        
        path_result = self.integrator.get_q3_dijkstra().sPaCeNeT_paThOpTimZr_find_shortest_path(start_sat, end_sat)
        mst = self.integrator.get_q3_mst().sPaCeNeT_mStKrusKalEnGine_find_mst()
        inf = oRbiTCaLc_inFeRenceProCesSor_Inference(["P IMPLIES Q", "P"], "Q").oRbiTCaLc_inFeRenceProCesSor_is_valid_inference()
        
        return {
            'path_cost': path_result['cost'], 
            'mst_cost': mst['total_cost'], 
            'logic_valid': inf,
            'dijkstra_path': path_result['path'],
            'dijkstra_cost': path_result['cost']
        }