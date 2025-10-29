import tkinter as tk
from tkinter import messagebox
import os
from openpyxl import Workbook, load_workbook

# File path for Excel
file = os.path.join(os.path.dirname(__file__), "daily_entries.xlsx")

# Column headers
headers = [
    "Zone", "Month", "Date", "Bill No", "Type", "FOC", "FBO Name", "Location",
    "FSO Name", "District", "Qty Kg", "Cost/Kg", "Total Amount", "Vechile",
    "Executive", "Paid/Np", "Entrollment By", "Phone No", "Address"
]

# Create Excel file if not exists
if not os.path.exists(file):
    wb = Workbook()
    ws = wb.active
    ws.append(headers)
    wb.save(file)

# Save entry to Excel
def save_entry():
    values = [entries[h].get() for h in headers]

    try:
        wb = load_workbook(file)
        ws = wb.active
        ws.append(values)
        wb.save(file)
        messagebox.showinfo("Saved", "✅ Entry saved successfully!")
        clear_form()
    except PermissionError:
        messagebox.showerror("Error", "❌ Please close 'daily_entries.xlsx' before saving.")

# Clear all fields
def clear_form():
    for h in headers:
        entries[h].delete(0, tk.END)

# Tkinter window
root = tk.Tk()
root.title("Daily Data Entry")
root.geometry("500x700")  # Bigger window

frame = tk.Frame(root, padx=20, pady=20)
frame.pack(fill="both", expand=True)

entries = {}
for i, h in enumerate(headers):
    label = tk.Label(frame, text=h, anchor="w", font=("Arial", 11))
    label.grid(row=i, column=0, sticky="w", pady=5)
    entry = tk.Entry(frame, width=40, font=("Arial", 11))
    entry.grid(row=i, column=1, pady=5)
    entries[h] = entry

# Buttons
save_btn = tk.Button(frame, text="💾 Save Entry", command=save_entry, bg="green", fg="white", font=("Arial", 12, "bold"))
save_btn.grid(row=len(headers), column=0, pady=15)

clear_btn = tk.Button(frame, text="🧹 Clear Form", command=clear_form, bg="orange", fg="black", font=("Arial", 12, "bold"))
clear_btn.grid(row=len(headers), column=1, pady=15)

root.mainloop()
