import pandas as pd
import os

# Define headers (always same)
headers = [
    "Zone", "Month", "Date", "Bill No", "Type", "FOC", "FBO Name", "Location",
    "FSO Name", "District", "Qty Kg", "Cost/Kg", "Total Amount", "Vechile",
    "Executive", "Paid/Np", "Entrollment By", "Phone No", "Address"
]

# File name where data will be stored
file_name = "daily_entries.xlsx"

# Check if file exists, if not create new DataFrame
if os.path.exists(file_name):
    df = pd.read_excel(file_name)
else:
    df = pd.DataFrame(columns=headers)

# Take input from user (daily entry)
new_entry = []
for col in headers:
    value = input(f"Enter {col}: ")
    new_entry.append(value)

# Add new row
df.loc[len(df)] = new_entry

# Save back to Excel
df.to_excel(file_name, index=False)
print("✅ Entry saved successfully!")
