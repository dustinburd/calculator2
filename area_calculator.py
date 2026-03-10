import tkinter as tk
from tkinter import ttk

def calculate(*args):
    try:
        length_str = length_var.get()
        width_str = width_var.get()
        
        # If both are empty or one is empty, reset area
        if not length_str and not width_str:
            area_var.set("")
            return
            
        length = float(length_str)
        width = float(width_str)
        
        if length < 0 or width < 0:
            area_var.set("Invalid (must be >= 0)")
            return
            
        area = length * width
        
        # Format area nicely (e.g. 10.5 not 10.50)
        formatted = f"{area:g}"
        area_var.set(formatted)
        
    except ValueError:
        area_var.set("Invalid number")

# Setup main window
root = tk.Tk()
root.title("Area Calculator")
root.geometry("360x280")
root.resizable(False, False)

# Set a slightly modern style
try:
    style = ttk.Style(root)
    style.theme_use("clam")
    
    style.configure("TFrame", background="#f8fafc")
    style.configure("TLabel", background="#f8fafc", foreground="#334155", font=("Segoe UI", 10))
    style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"), foreground="#0f172a")
    style.configure("ResultLabel.TLabel", font=("Segoe UI", 10, "bold"), foreground="#6366f1")
    style.configure("ResultValue.TLabel", font=("Segoe UI", 24, "bold"), foreground="#4f46e5")
except:
    pass # fallback to default if theme fails

root.configure(background="#f8fafc")

main_frame = ttk.Frame(root, padding="25 25 25 25")
main_frame.pack(fill=tk.BOTH, expand=True)

# Variables
length_var = tk.StringVar()
width_var = tk.StringVar()
area_var = tk.StringVar()

length_var.trace_add("write", calculate)
width_var.trace_add("write", calculate)

# Header
header = ttk.Label(main_frame, text="Area Calculator", style="Header.TLabel")
header.grid(row=0, column=0, columnspan=2, pady=(0, 25), sticky="n")

# Length Input
ttk.Label(main_frame, text="Length:").grid(row=1, column=0, sticky="e", padx=(0, 15), pady=10)
length_entry = ttk.Entry(main_frame, textvariable=length_var, font=("Segoe UI", 11), width=16)
length_entry.grid(row=1, column=1, sticky="w", pady=10)

# Width Input
ttk.Label(main_frame, text="Width:").grid(row=2, column=0, sticky="e", padx=(0, 15), pady=10)
width_entry = ttk.Entry(main_frame, textvariable=width_var, font=("Segoe UI", 11), width=16)
width_entry.grid(row=2, column=1, sticky="w", pady=10)

# Separator
separator = ttk.Separator(main_frame, orient="horizontal")
separator.grid(row=3, column=0, columnspan=2, sticky="ew", pady=20)

# Area Output
ttk.Label(main_frame, text="TOTAL AREA", style="ResultLabel.TLabel").grid(row=4, column=0, sticky="e", padx=(0, 15))
area_label = ttk.Label(main_frame, textvariable=area_var, style="ResultValue.TLabel")
area_label.grid(row=4, column=1, sticky="w")

# Focus first input
length_entry.focus()

root.mainloop()
