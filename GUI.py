import tkinter as tk
from tkinter import filedialog, messagebox, ttk

def load_data(filename):
    try:
        with open(filename, "r") as f:
            lines = [line.strip() for line in f if line.strip()]
        if not lines or len(lines) < 2:
            raise ValueError("File is missing candidate names or scores.")
        candidates = [name for name in lines[0].split(";") if name]
        n_candidates = len(candidates)
        scores = []
        for line in lines[1:]:
            vals = [val.strip() for val in line.split(";")]
            if len(vals) != n_candidates:
                raise ValueError("Score line does not match candidate count.")
            try:
                ivals = [int(val) for val in vals]
                if any(s < 0 or s > 9 for s in ivals):
                    raise ValueError("Scores must be integers between 0 and 9.")
                scores.append(ivals)
            except Exception:
                raise ValueError("Non-integer score detected.")
        if not scores:
            raise ValueError("No valid voter scores found.")
        averages = {c: sum(row[i] for row in scores)/len(scores) for i, c in enumerate(candidates)}
        return averages
    except Exception as e:
        raise

def display_results(results):
    sorted_results = sorted(results.items(), key=lambda x: (-x[1], x[0]))
    result_window = tk.Toplevel()
    result_window.title("Election Results")
    tree = ttk.Treeview(result_window, columns=("Candidate", "Average"), show="headings")
    tree.heading("Candidate", text="Candidate")
    tree.heading("Average", text="Average Score")
    for name, avg in sorted_results:
        tree.insert("", "end", values=(name, f"{avg:.2f}"))
    tree.pack(fill="both", expand=True)
    # Enable vertical scrolling
    scrollbar = ttk.Scrollbar(result_window, orient="vertical", command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side="right", fill="y")
        
def main():
    root = tk.Tk()
    root.title("Voting Results Loader")
    def open_file():
        filename = filedialog.askopenfilename(
            title="Select voting results file",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if filename:
            try:
                results = load_data(filename)
                display_results(results)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {e}")
    load_btn = tk.Button(root, text="Load Election Data File", command=open_file)
    load_btn.pack(pady=30, padx=30)
    root.mainloop()

if __name__ == "__main__":
    main()

