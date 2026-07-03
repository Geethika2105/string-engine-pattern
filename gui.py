"""
Modern GUI for String Pattern Matching Engine

This module provides a professional Tkinter-based GUI for the pattern matching engine.
Features: Dark mode, search history, result highlighting, performance charts, file upload
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from algorithms import ALGORITHMS
from utils import filehandler, timer, visualizer


class PatternMatchingGUI:
    """Main GUI Application Class"""
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("String Pattern Matching Engine")
        self.root.geometry("1400x800")
        
        # Set style
        self.style = ttk.Style()
        self.dark_mode = False
        self.set_light_theme()
        
        # Application variables
        self.search_history = []
        self.current_results = []
        self.performance_data = {}
        
        # Create GUI elements
        self.create_menu_bar()
        self.create_main_interface()
        
        # Center window
        self.center_window()
    
    def center_window(self):
        """Center the window on screen."""
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (self.root.winfo_width() // 2)
        y = (self.root.winfo_screenheight() // 2) - (self.root.winfo_height() // 2)
        self.root.geometry(f"+{x}+{y}")
    
    def set_light_theme(self):
        """Apply light theme."""
        self.style.theme_use('clam')
        self.root.configure(bg='#f0f0f0')
        self.dark_mode = False
    
    def set_dark_theme(self):
        """Apply dark theme."""
        self.style.theme_use('clam')
        self.root.configure(bg='#2b2b2b')
        self.dark_mode = True
    
    def toggle_dark_mode(self):
        """Toggle between dark and light modes."""
        if self.dark_mode:
            self.set_light_theme()
        else:
            self.set_dark_theme()
        messagebox.showinfo("Theme", "Theme changed! (Restart recommended for best appearance)")
    
    def create_menu_bar(self):
        """Create the menu bar."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open Text File", command=self.load_file)
        file_menu.add_command(label="Export Results", command=self.export_results)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Toggle Dark Mode", command=self.toggle_dark_mode)
        view_menu.add_command(label="Clear History", command=self.clear_history)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Algorithm Info", command=self.show_algorithm_info)
    
    def create_main_interface(self):
        """Create the main interface layout."""
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Top section: Input controls
        control_frame = ttk.LabelFrame(main_frame, text="Search Controls", padding=10)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Text input
        ttk.Label(control_frame, text="Text to Search:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.text_input = scrolledtext.ScrolledText(control_frame, height=6, width=50)
        self.text_input.grid(row=1, column=0, columnspan=3, sticky=tk.EW, pady=5)
        
        # Pattern input
        ttk.Label(control_frame, text="Pattern:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.pattern_input = ttk.Entry(control_frame, width=50)
        self.pattern_input.grid(row=2, column=1, columnspan=2, sticky=tk.EW, pady=5)
        self.pattern_input.bind('<Return>', lambda e: self.search())
        
        # Algorithm selection
        ttk.Label(control_frame, text="Algorithm:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.algorithm_var = tk.StringVar(value="Naive")
        self.algorithm_combo = ttk.Combobox(control_frame, textvariable=self.algorithm_var,
                                            values=list(ALGORITHMS.keys()), state='readonly', width=30)
        self.algorithm_combo.grid(row=3, column=1, sticky=tk.EW, pady=5)
        
        # Case insensitive option
        self.case_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(control_frame, text="Case Insensitive", variable=self.case_var).grid(row=3, column=2, padx=5)
        
        # Buttons frame
        button_frame = ttk.Frame(control_frame)
        button_frame.grid(row=4, column=0, columnspan=3, sticky=tk.EW, pady=10)
        
        self.search_btn = ttk.Button(button_frame, text="Search", command=self.search)
        self.search_btn.pack(side=tk.LEFT, padx=5)
        
        self.compare_btn = ttk.Button(button_frame, text="Compare All", command=self.compare_algorithms)
        self.compare_btn.pack(side=tk.LEFT, padx=5)
        
        self.clear_btn = ttk.Button(button_frame, text="Clear All", command=self.clear_all)
        self.clear_btn.pack(side=tk.LEFT, padx=5)
        
        self.load_btn = ttk.Button(button_frame, text="Load File", command=self.load_file)
        self.load_btn.pack(side=tk.LEFT, padx=5)
        
        control_frame.columnconfigure(0, weight=1)
        control_frame.columnconfigure(1, weight=2)
        
        # Main content area
        content_frame = ttk.Frame(main_frame)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left section: Results
        left_frame = ttk.LabelFrame(content_frame, text="Results", padding=10)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        # Results info
        info_frame = ttk.Frame(left_frame)
        info_frame.pack(fill=tk.X, pady=(0, 5))
        
        ttk.Label(info_frame, text="Matches Found:").pack(side=tk.LEFT, padx=5)
        self.matches_label = ttk.Label(info_frame, text="0", foreground="blue", font=("Arial", 12, "bold"))
        self.matches_label.pack(side=tk.LEFT, padx=5)
        
        ttk.Label(info_frame, text="Time:").pack(side=tk.LEFT, padx=5)
        self.time_label = ttk.Label(info_frame, text="0.000000s", foreground="green", font=("Arial", 10, "bold"))
        self.time_label.pack(side=tk.LEFT, padx=5)
        
        # Results display
        self.results_text = scrolledtext.ScrolledText(left_frame, height=20, width=50, state=tk.DISABLED)
        self.results_text.pack(fill=tk.BOTH, expand=True)
        
        # Right section: Performance chart
        right_frame = ttk.LabelFrame(content_frame, text="Performance Analysis", padding=10)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        self.chart_frame = ttk.Frame(right_frame)
        self.chart_frame.pack(fill=tk.BOTH, expand=True)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def search(self):
        """Perform search with selected algorithm."""
        text = self.text_input.get("1.0", tk.END).strip()
        pattern = self.pattern_input.get().strip()
        algorithm_name = self.algorithm_var.get()
        case_insensitive = self.case_var.get()
        
        # Validation
        if not text:
            messagebox.showwarning("Input Error", "Please enter text to search!")
            return
        
        if not pattern:
            messagebox.showwarning("Input Error", "Please enter a pattern!")
            return
        
        try:
            # Get algorithm
            algo_module = ALGORITHMS[algorithm_name]
            
            # Perform search with timing
            self.status_var.set(f"Searching with {algorithm_name}...")
            self.root.update()
            
            matches, elapsed_time = timer.measure_time(
                algo_module.search,
                text, pattern, case_insensitive
            )
            
            self.current_results = matches
            self.performance_data[algorithm_name] = elapsed_time
            
            # Display results
            self.display_results(matches, text, pattern, algorithm_name, elapsed_time)
            
            # Add to history
            self.search_history.append({
                "text_len": len(text),
                "pattern": pattern,
                "algorithm": algorithm_name,
                "matches": len(matches),
                "time": elapsed_time
            })
            
            self.status_var.set(f"Search complete - Found {len(matches)} match(es) in {elapsed_time:.6f}s")
        
        except Exception as e:
            messagebox.showerror("Error", f"Search failed: {str(e)}")
            self.status_var.set("Search failed")
    
    def display_results(self, matches, text, pattern, algorithm_name, elapsed_time):
        """Display search results."""
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete("1.0", tk.END)
        
        # Results header
        header = f"""{'='*50}
Algorithm: {algorithm_name}
Pattern: "{pattern}"
Text Length: {len(text)} characters
Matches Found: {len(matches)}
Execution Time: {elapsed_time:.6f} seconds ({elapsed_time * 1_000_000:.2f} μs)
{'='*50}\n\n"""
        
        self.results_text.insert(tk.END, header)
        
        if matches:
            # Display match positions
            self.results_text.insert(tk.END, "Match Positions:\n")
            for i, pos in enumerate(matches, 1):
                context_start = max(0, pos - 20)
                context_end = min(len(text), pos + len(pattern) + 20)
                context = text[context_start:context_end]
                
                self.results_text.insert(tk.END, f"\n[{i}] Position {pos}:\n")
                self.results_text.insert(tk.END, f"    ...{context}...\n")
        else:
            self.results_text.insert(tk.END, "No matches found.")
        
        self.results_text.config(state=tk.DISABLED)
        
        # Update labels
        self.matches_label.config(text=str(len(matches)))
        self.time_label.config(text=f"{elapsed_time:.6f}s")
    
    def compare_algorithms(self):
        """Compare all algorithms."""
        text = self.text_input.get("1.0", tk.END).strip()
        pattern = self.pattern_input.get().strip()
        case_insensitive = self.case_var.get()
        
        if not text or not pattern:
            messagebox.showwarning("Input Error", "Please enter both text and pattern!")
            return
        
        self.status_var.set("Comparing all algorithms...")
        self.root.update()
        
        self.performance_data.clear()
        comparison_results = {}
        
        try:
            for algo_name, algo_module in ALGORITHMS.items():
                matches, elapsed_time = timer.measure_time(
                    algo_module.search,
                    text, pattern, case_insensitive
                )
                
                self.performance_data[algo_name] = elapsed_time
                comparison_results[algo_name] = {
                    "matches": len(matches),
                    "time": elapsed_time
                }
            
            # Display comparison
            self.display_comparison(comparison_results, text, pattern)
            self.plot_performance_chart()
            
            self.status_var.set("Comparison complete")
        
        except Exception as e:
            messagebox.showerror("Error", f"Comparison failed: {str(e)}")
    
    def display_comparison(self, results, text, pattern):
        """Display comparison results."""
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete("1.0", tk.END)
        
        header = f"""{'='*50}
ALGORITHM COMPARISON
{'='*50}
Text Length: {len(text)} characters
Pattern: "{pattern}"
{'='*50}\n\n"""
        
        self.results_text.insert(tk.END, header)
        self.results_text.insert(tk.END, f"{'Algorithm':<18} {'Matches':<12} {'Time (s)':<15} {'Time (μs)':<12}\n")
        self.results_text.insert(tk.END, "-" * 60 + "\n")
        
        sorted_results = sorted(results.items(), key=lambda x: x[1]["time"])
        
        for algo, data in sorted_results:
            time_s = data["time"]
            time_us = time_s * 1_000_000
            self.results_text.insert(tk.END, f"{algo:<18} {data['matches']:<12} {time_s:<15.6f} {time_us:<12.2f}\n")
        
        # Highlight fastest
        fastest = sorted_results[0]
        self.results_text.insert(tk.END, f"\n✓ FASTEST: {fastest[0]} ({fastest[1]['time']:.6f}s)\n")
        
        self.results_text.config(state=tk.DISABLED)
    
    def plot_performance_chart(self):
        """Plot performance comparison chart."""
        if not self.performance_data:
            return
        
        # Clear previous chart
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        # Create figure
        fig = visualizer.create_performance_chart(self.performance_data)
        
        # Embed in Tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        plt.close(fig)
    
    def clear_all(self):
        """Clear all inputs and results."""
        self.text_input.delete("1.0", tk.END)
        self.pattern_input.delete(0, tk.END)
        self.results_text.config(state=tk.NORMAL)
        self.results_text.delete("1.0", tk.END)
        self.results_text.config(state=tk.DISABLED)
        self.matches_label.config(text="0")
        self.time_label.config(text="0.000000s")
        self.performance_data.clear()
        
        # Clear chart
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        self.status_var.set("Cleared")
    
    def load_file(self):
        """Load text from file."""
        file_path = filedialog.askopenfilename(
            title="Select a text file",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            content, error = filehandler.read_file(file_path)
            
            if error:
                messagebox.showerror("Error", error)
            else:
                self.text_input.delete("1.0", tk.END)
                self.text_input.insert("1.0", content)
                self.status_var.set(f"Loaded: {os.path.basename(file_path)}")
    
    def export_results(self):
        """Export results to file."""
        if not self.current_results:
            messagebox.showwarning("No Results", "Please perform a search first!")
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
        )
        
        if file_path:
            text = self.text_input.get("1.0", tk.END).strip()
            pattern = self.pattern_input.get().strip()
            algorithm = self.algorithm_var.get()
            
            report = f"""SEARCH RESULTS REPORT
{'='*60}
Algorithm: {algorithm}
Pattern: "{pattern}"
Text Length: {len(text)} characters
Total Matches: {len(self.current_results)}

Match Positions:
{', '.join(map(str, self.current_results))}

Generated by String Pattern Matching Engine
{'='*60}
"""
            
            success, message = filehandler.save_file(file_path, report)
            
            if success:
                messagebox.showinfo("Success", message)
                self.status_var.set(f"Results exported to {os.path.basename(file_path)}")
            else:
                messagebox.showerror("Error", message)
    
    def clear_history(self):
        """Clear search history."""
        self.search_history.clear()
        messagebox.showinfo("History", "Search history cleared!")
    
    def show_about(self):
        """Show about dialog."""
        messagebox.showinfo("About", 
            "String Pattern Matching Engine\n\n"
            "A professional text searching application with multiple algorithms.\n\n"
            "Version 1.0\n"
            "© 2024 Academic Project\n\n"
            "Algorithms: Naive, KMP, Rabin-Karp, Boyer-Moore")
    
    def show_algorithm_info(self):
        """Show algorithm information."""
        info_text = """STRING PATTERN MATCHING ALGORITHMS

1. NAIVE PATTERN MATCHING
   • Time: O(n*m)
   • Space: O(1)
   • Description: Brute force approach
   • Best for: Educational purposes

2. KMP (KNUTH-MORRIS-PRATT)
   • Time: O(n + m)
   • Space: O(m)
   • Description: Uses LPS array
   • Best for: Medium patterns

3. RABIN-KARP
   • Time: O(n + m) avg, O(n*m) worst
   • Space: O(1)
   • Description: Uses rolling hash
   • Best for: Multiple patterns

4. BOYER-MOORE
   • Time: O(n/m) best, O(n*m) worst
   • Space: O(k) alphabet size
   • Description: Right-to-left comparison
   • Best for: Large texts, small patterns
"""
        messagebox.showinfo("Algorithm Information", info_text)


def main():
    """Main entry point."""
    root = tk.Tk()
    app = PatternMatchingGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
