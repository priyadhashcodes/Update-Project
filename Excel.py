import pandas as pd
import os

# Step 1: File input
file_path = input("Enter the Excel file path (e.g., mydata/PY.xlsx): ").strip()
if not os.path.isfile(file_path):
    print(f"❌ File not found: {file_path}")
    exit()

# Step 2: Sheet name input
sheet_name = input("Enter the sheet name (default = Sheet1): ").strip()
if sheet_name == "":
    sheet_name = "Sheet1"

# Step 3: Load the data and clean headers
try:
    df = pd.read_excel(file_path, sheet_name=sheet_name)
    df.columns = df.columns.astype(str).str.strip().str.replace('\u00A0', ' ', regex=True)
except Exception as e:
    print(f"❌ Error loading file: {e}")
    exit()

# Step 4: Show column options
print("\n📋 Available Columns:")
for idx, col in enumerate(df.columns, start=1):
    print(f"{idx}. {col}")

# Step 5: User selects column
try:
    selected = int(input("\nEnter the column number to split by: "))
    if not (1 <= selected <= len(df.columns)):
        raise ValueError("Invalid number")
except Exception as e:
    print(f"❌ Invalid selection: {e}")
    exit()

group_column = df.columns[selected - 1]
df[group_column] = df[group_column].astype(str).str.strip()

# Step 6: Output path
output_path = os.path.join(os.path.dirname(file_path), "output_split.xlsx")

# Step 7: Save to Excel with all sheets
with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    # ✅ Save full original data as "Main"
    df.to_excel(writer, sheet_name="Main", index=False)

    # ✅ Save grouped sheets
    for group_name, group_df in df.groupby(group_column):
        sheet_title = str(group_name).strip()[:31].replace("/", "-") or "Blank"
        group_df.to_excel(writer, sheet_name=sheet_title, index=False)

print(f"\n✅ Done! Full data saved in 'Main', and split sheets by '{group_column}' in:\n{output_path}")
