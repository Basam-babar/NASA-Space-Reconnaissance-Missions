class misSionConTrol_ouTputForMaTter_OutputFormatter:
    def format(self, q1, q2, q3):
        return f"""NASA MISSION REPORT
-------------------
Q1 GRAPH ANALYSIS
  Directed: {q1['directed']}
  Connected: {q1['connected']}

Q2 RELATION ANALYSIS
  Reflexive: {q2['reflexive']}
  Symmetric: {q2['symmetric']}
  Transitive: {q2['transitive']}

Q3 OPTIMIZATION & LOGIC
  Path Cost: {q3['path_cost']}
  MST Cost: {q3['mst_cost']}
  Logic Valid: {q3['logic_valid']}
"""
    
    def format_to_file(self, q1, q2, q3, filepath):
        with open(filepath, 'w') as f:
            f.write(self.format(q1, q2, q3))