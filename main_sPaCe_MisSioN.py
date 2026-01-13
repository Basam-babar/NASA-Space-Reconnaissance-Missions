import os
import sys

def main():
    print("Initializing Mission...")
    
    from misSion_ConTrol.daTa_ParSeR import misSionConTrol_daTaParSeR_FileParser
    from misSion_ConTrol.inTeGraTor_MoDule import misSionConTrol_inTeGraTorMoDule_Integrator
    from misSion_ConTrol.queRy_ExeCutor import misSionConTrol_queRyExeCuTor_QueryExecutor
    from misSion_ConTrol.ouTput_ForMaTter import misSionConTrol_ouTputForMaTter_OutputFormatter
    
    base_path = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_path, 'data_I_O', 'input_satellite_network.txt')
    
    print(f"Looking for data at: {data_path}")
    print(f"File exists: {os.path.exists(data_path)}")
    
    if not os.path.exists(data_path):
        print(f"Error: Data file not found at {data_path}")
        print(f"Current directory: {os.getcwd()}")
        print(f"Base path: {base_path}")
        return
    
    parser = misSionConTrol_daTaParSeR_FileParser()
    network_data = parser.misSionConTrol_daTaParSeR_parse_satellite_network(data_path)
    
    print(f"Parsed {len(network_data['nodes'])} nodes and {len(network_data['edges'])} edges")
    
    if not network_data['nodes'] or not network_data['edges']:
        print("Error: Invalid network data")
        print(f"Nodes: {network_data['nodes']}")
        print(f"Edges: {network_data['edges']}")
        return
    
    data = {'network': network_data}
    
    print("Creating integrator...")
    integrator = misSionConTrol_inTeGraTorMoDule_Integrator(data)
    executor = misSionConTrol_queRyExeCuTor_QueryExecutor(integrator)
    
    print("Executing Queries...")
    q1 = executor.execute_q1()
    q2 = executor.execute_q2()
    q3 = executor.execute_q3()
    
    print("\nResults:")
    print(f"Q1 - Directed: {q1['directed']}, Connected: {q1['connected']}")
    print(f"Q2 - Reflexive: {q2['reflexive']}, Symmetric: {q2['symmetric']}, Transitive: {q2['transitive']}")
    print(f"Q3 - Path Cost: {q3['path_cost']}, MST Cost: {q3['mst_cost']}, Logic Valid: {q3['logic_valid']}")
    
    formatter = misSionConTrol_ouTputForMaTter_OutputFormatter()
    output_path = os.path.join(base_path, 'mission_results.txt')
    formatter.format_to_file(q1, q2, q3, output_path)
    print(f"\nMission Complete. Results saved to '{output_path}'.")

if __name__ == "__main__":
    main()