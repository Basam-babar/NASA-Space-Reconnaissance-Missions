import tkinter as tk
from tkinter import ttk, messagebox
import os
import threading
import time
import sys
EXPECTED_OUTPUTS = {
    'Q1_strong_connectivity': True,
    'Q2_set_union': ['SAT_001', 'SAT_002', 'SAT_003', 'SAT_004', 'SAT_005', 'SAT_001'],
    'Q3_dijkstra_path': ['SAT_001', 'SAT_003', 'SAT_004', 'SAT_005'],
    'Q3_dijkstra_cost': 1400
}

class sPaCeMisSioNGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("NASA Space Mission Control - Test Validator")
        self.root.geometry("1500x1100")
        self.root.configure(bg="#0a0e27")
        
        self.is_running = False
        self.actual_results = {}
        self.setup_ui()
    
    def setup_ui(self):
        self.main_canvas = tk.Canvas(self.root, bg="#0a0e27", highlightthickness=0)
        self.main_canvas.pack(fill=tk.BOTH, expand=True)
        
        self.main_frame = tk.Frame(self.main_canvas, bg="#0a0e27")
        self.canvas_window = self.main_canvas.create_window(0, 0, window=self.main_frame, anchor="nw")
        self.main_canvas.bind("<Configure>", self.on_canvas_configure)
        
        self.create_header()
        self.create_control_panel()
        self.create_comparison_display()
    
    def on_canvas_configure(self, event):
        self.main_canvas.itemconfig(self.canvas_window, width=event.width)
    
    def create_header(self):
        header_frame = tk.Frame(self.main_frame, bg="#0f1a3d", height=100)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        title_container = tk.Frame(header_frame, bg="#0f1a3d")
        title_container.pack(expand=True)
        
        title_label = tk.Label(title_container, text="NASA SPACE MISSION CONTROL - TEST VALIDATOR",
                              font=("Courier New", 24, "bold"), 
                              fg="#00ffff", bg="#0f1a3d")
        title_label.pack()
        
        subtitle_label = tk.Label(title_container, 
                                 text="Expected Output vs Actual Output Comparison",
                                 font=("Courier New", 11),
                                 fg="#00ff88", bg="#0f1a3d")
        subtitle_label.pack()
    
    def create_control_panel(self):
        control_frame = tk.Frame(self.main_frame, bg="#1a2847", height=70)
        control_frame.pack(fill=tk.X, padx=15, pady=15)
        control_frame.pack_propagate(False)
        
        inner_frame = tk.Frame(control_frame, bg="#1a2847")
        inner_frame.pack(expand=True)
        
        self.run_button = tk.Button(inner_frame, text=">> RUN TEST",
                                   command=self.run_mission,
                                   font=("Courier New", 12, "bold"),
                                   bg="#00ff88", fg="#000000",
                                   padx=25, pady=12,
                                   relief=tk.FLAT,
                                   cursor="hand2")
        self.run_button.pack(side=tk.LEFT, padx=10)
        
        clear_button = tk.Button(inner_frame, text="XX CLEAR",
                                command=self.clear_results,
                                font=("Courier New", 12, "bold"),
                                bg="#ff4444", fg="#ffffff",
                                padx=25, pady=12,
                                relief=tk.FLAT,
                                cursor="hand2")
        clear_button.pack(side=tk.LEFT, padx=10)
        
        export_button = tk.Button(inner_frame, text="EXPORT REPORT",
                                 command=self.export_results,
                                 font=("Courier New", 11, "bold"),
                                 bg="#0099ff", fg="#ffffff",
                                 padx=20, pady=12,
                                 relief=tk.FLAT,
                                 cursor="hand2")
        export_button.pack(side=tk.LEFT, padx=10)
        
        self.status_label = tk.Label(inner_frame, text="STATUS: READY",
                                    font=("Courier New", 10, "bold"),
                                    fg="#00ffff", bg="#1a2847")
        self.status_label.pack(side=tk.RIGHT, padx=20)
    
    def create_comparison_display(self):
        comparison_frame = tk.LabelFrame(self.main_frame, text="TEST RESULTS - EXPECTED vs ACTUAL",
                                        font=("Courier New", 11, "bold"),
                                        fg="#ffaa00", bg="#1a2847",
                                        labelanchor="nw")
        comparison_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)
        
        progress_container = tk.Frame(comparison_frame, bg="#1a2847")
        progress_container.pack(fill=tk.X, padx=10, pady=10)
        
        progress_label = tk.Label(progress_container, text="PROGRESS:",
                                 font=("Courier New", 9),
                                 fg="#00ff88", bg="#1a2847")
        progress_label.pack(side=tk.LEFT)
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_container, 
                                           variable=self.progress_var,
                                           maximum=100, length=600,
                                           mode='determinate')
        self.progress_bar.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        
        self.progress_text = tk.Label(progress_container, text="0%",
                                     font=("Courier New", 9),
                                     fg="#00ffff", bg="#1a2847")
        self.progress_text.pack(side=tk.LEFT, padx=10)
        
        text_frame = tk.Frame(comparison_frame, bg="#1a2847")
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scrollbar = ttk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.comparison_text = tk.Text(text_frame, height=25, width=140,
                                      bg="#0a0e27", fg="#00ff88",
                                      font=("Courier New", 8),
                                      yscrollcommand=scrollbar.set,
                                      relief=tk.FLAT, padx=10, pady=10)
        self.comparison_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.comparison_text.yview)
        self.comparison_text.config(state=tk.DISABLED)
    
    def update_status(self, status, progress):
        self.status_label.config(text=f"STATUS: {status}")
        self.progress_var.set(progress)
        self.progress_text.config(text=f"{int(progress)}%")
        self.root.update()
    
    def run_mission(self):
        if not self.is_running:
            self.is_running = True
            self.run_button.config(state=tk.DISABLED)
            thread = threading.Thread(target=self.execute_mission)
            thread.start()
    
    def execute_mission(self):
        try:
            self.update_status("INITIALIZING...", 10)
            time.sleep(0.3)
            
            base_path = os.path.dirname(os.path.abspath(__file__))
            sys.path.insert(0, base_path)
            
            data_path = os.path.join(base_path, 'data_I_O', 'input_satellite_network.txt')
            
            if not os.path.exists(data_path):
                messagebox.showerror("ERROR", f"Data file not found:\n{data_path}")
                self.reset_controls()
                return
            
            self.update_status("PARSING DATA...", 20)
            time.sleep(0.2)
            
            from misSion_ConTrol.daTa_ParSeR import misSionConTrol_daTaParSeR_FileParser
            
            parser = misSionConTrol_daTaParSeR_FileParser()
            network_data = parser.misSionConTrol_daTaParSeR_parse_satellite_network(data_path)
            
            if not network_data['nodes'] or not network_data['edges']:
                messagebox.showerror("ERROR", "Invalid network data")
                self.reset_controls()
                return
            
            self.update_status("BUILDING GRAPH...", 35)
            time.sleep(0.2)
            
            from misSion_ConTrol.inTeGraTor_MoDule import misSionConTrol_inTeGraTorMoDule_Integrator
            from misSion_ConTrol.queRy_ExeCutor import misSionConTrol_queRyExeCuTor_QueryExecutor
            
            data = {'network': network_data}
            integrator = misSionConTrol_inTeGraTorMoDule_Integrator(data)
            executor = misSionConTrol_queRyExeCuTor_QueryExecutor(integrator)
            
            self.update_status("EXECUTING Q1...", 50)
            time.sleep(0.2)
            q1 = executor.execute_q1()
            
            self.update_status("EXECUTING Q2...", 65)
            time.sleep(0.2)
            q2 = executor.execute_q2()
            
            self.update_status("EXECUTING Q3...", 80)
            time.sleep(0.2)
            q3 = executor.execute_q3()
            
            self.update_status("COMPILING RESULTS...", 95)
            time.sleep(0.2)
            
            self.actual_results = {
                'q1': q1,
                'q2': q2,
                'q3': q3
            }
            
            self.display_comparison()
            
            self.update_status("TEST COMPLETE", 100)
            messagebox.showinfo("SUCCESS", "Test execution completed!")
            
        except ImportError as e:
            messagebox.showerror("IMPORT ERROR", f"Module not found:\n{str(e)}\n\nMake sure all files are named correctly!")
            self.update_status("FAILED - Import Error", 0)
        except Exception as e:
            messagebox.showerror("ERROR", str(e))
            self.update_status("FAILED", 0)
        finally:
            self.reset_controls()
    
    def display_comparison(self):
        self.comparison_text.config(state=tk.NORMAL)
        self.comparison_text.delete(1.0, tk.END)
        
        q1_match = self.actual_results['q1']['connected'] == EXPECTED_OUTPUTS['Q1_strong_connectivity']
        q2_match = self.actual_results['q2'].get('set_union') == EXPECTED_OUTPUTS['Q2_set_union']
        q3_path_match = self.actual_results['q3'].get('dijkstra_path') == EXPECTED_OUTPUTS['Q3_dijkstra_path']
        q3_cost_match = self.actual_results['q3'].get('dijkstra_cost') == EXPECTED_OUTPUTS['Q3_dijkstra_cost']
        
        all_pass = q1_match and q2_match and q3_path_match and q3_cost_match
        
        output = f"""
 {'='*160}
 TEST VALIDATION REPORT
 {'='*160}

 Q1_STRONG_CONNECTIVITY
 {'-'*160}
  EXPECTED:  {EXPECTED_OUTPUTS['Q1_strong_connectivity']}
  ACTUAL:    {self.actual_results['q1']['connected']}
  STATUS:    {('PASS [OK]' if q1_match else 'FAIL [MISMATCH]')}

 Q2_SET_UNION
 {'-'*160}
  EXPECTED:  {EXPECTED_OUTPUTS['Q2_set_union']}
  ACTUAL:    {self.actual_results['q2'].get('set_union', 'N/A')}
  STATUS:    {('PASS [OK]' if q2_match else 'FAIL [MISMATCH]')}

 Q3_DIJKSTRA_PATH
 {'-'*160}
  EXPECTED:  {EXPECTED_OUTPUTS['Q3_dijkstra_path']}
  ACTUAL:    {self.actual_results['q3'].get('dijkstra_path', 'N/A')}
  STATUS:    {('PASS [OK]' if q3_path_match else 'FAIL [MISMATCH]')}

 Q3_DIJKSTRA_COST
 {'-'*160}
  EXPECTED:  {EXPECTED_OUTPUTS['Q3_dijkstra_cost']}
  ACTUAL:    {self.actual_results['q3'].get('dijkstra_cost', 'N/A')}
  STATUS:    {('PASS [OK]' if q3_cost_match else 'FAIL [MISMATCH]')}

 {'='*160}
 OVERALL RESULT: {('ALL TESTS PASSED ' if all_pass else 'SOME TESTS FAILED')}
 {'='*160}
"""
        
        self.comparison_text.insert(tk.END, output)
        self.comparison_text.config(state=tk.DISABLED)
    
    def reset_controls(self):
        self.is_running = False
        self.run_button.config(state=tk.NORMAL)
    
    def clear_results(self):
        self.comparison_text.config(state=tk.NORMAL)
        self.comparison_text.delete(1.0, tk.END)
        self.comparison_text.config(state=tk.DISABLED)
        
        self.progress_var.set(0)
        self.progress_text.config(text="0%")
        self.status_label.config(text="STATUS: READY")
        self.actual_results = {}
    
    def export_results(self):
        try:
            base_path = os.path.dirname(os.path.abspath(__file__))
            export_path = os.path.join(base_path, 'test_report.txt')
            
            with open(export_path, 'w') as f:
                f.write(self.comparison_text.get(1.0, tk.END))
            
            messagebox.showinfo("SUCCESS", f"Test report exported to:\n{export_path}")
        except Exception as e:
            messagebox.showerror("ERROR", f"Export failed: {str(e)}")

def main():
    root = tk.Tk()
    gui = sPaCeMisSioNGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()