class misSionConTrol_inTeGraTorMoDule_Integrator:
    def __init__(self, data):
        from oRbiT_CalC.seT_OpEraTions import oRbiTCaLc_seTOpS_CustomSet
        from sPaCe_NeTwOrK.neTwRk_CreaTor import sPaCeNeT_neTwRkCrE_GraphCreator
        from sPaCe_NeTwOrK.gRaph_AnAlyZer import sPaCeNeT_gRaphAnlyZr_GraphAnalyzer
        from sPaCe_NeTwOrK.paTh_OpTimZr_Dijk import sPaCeNeT_paThOpTimZr_DijkstraEngine
        from sPaCe_NeTwOrK.mSt_KrusKal_EnGine import sPaCeNeT_mStKrusKalEnGine_KruskalsAlgorithm
        
        self.data = data
        self.sat_set = oRbiTCaLc_seTOpS_CustomSet([n['id'] for n in data['network']['nodes']])
        self.graph = sPaCeNeT_neTwRkCrE_GraphCreator(self.sat_set, is_directed=False)
        
        for e in data['network']['edges']:
            cost = e.get('cost', 1)
            self.graph.add_edge(e['source'], e['target'], cost)
        
        self.analyzer = sPaCeNeT_gRaphAnlyZr_GraphAnalyzer(self.graph)
        self.dijkstra = sPaCeNeT_paThOpTimZr_DijkstraEngine(self.graph)
        self.mst = sPaCeNeT_mStKrusKalEnGine_KruskalsAlgorithm(self.graph)

    def get_q1(self): 
        return self.analyzer
    
    def get_q2_set(self): 
        return self.sat_set
    
    def get_graph_edges(self): 
        return self.graph.get_edges()
    
    def get_q3_dijkstra(self): 
        return self.dijkstra
    
    def get_q3_mst(self): 
        return self.mst