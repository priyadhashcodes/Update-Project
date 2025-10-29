import pdfplumber
import pandas as pd

# Load your PDF file
pdf_path = r"C:\Users\Priya\Music\DDDPP\priya.pdf"
output_excel = r"C:\Users\Priya\Music\DDDPP\final_invoice.xlsx"

all_rows = []
columns = ["Sr. No.", "Pack Code", "Var / Pack Desc.", "HSN Code", "Batch No.", "MRP / Pack", "Unit", "No. of PKT / Unit",
           "Qty in Units", "Rate / Unit", "Base Value", "Discnt Rs", "Discount", "Taxable TO", "SGST %", "SGST Amount",
           "CGST %", "CGST Amount", "Gross Value"]

with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        table = page.extract_table()
        if table:
            for row in table:
                if len(row) == len(columns):  # Ensure correct column count
                    all_rows.append(row)

# Convert to DataFrame
df = pd.DataFrame(all_rows, columns=columns)

# Drop headers repeated within the table
df = df[df["Sr. No."].str.contains(r'\d', na=False)]

# Save to Excel
df.to_excel(output_excel, index=False)

print("✅ PDF table extracted and saved to Excel:")
print(output_excel)
