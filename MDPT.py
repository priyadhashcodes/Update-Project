from flask import Flask, request, send_file, render_template_string
import pandas as pd
import os
import re
from werkzeug.utils import secure_filename
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from openpyxl.utils import get_column_letter

app = Flask(__name__)

UPLOAD_FOLDER = '/home/Murali/mysite/uploads'
OUTPUT_FOLDER = '/home/Murali/mysite/outputs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

HTML_FORM = """
<!DOCTYPE html>
<html>
<head>
    <title>Upload Excel File</title>
    <style>
        body { font-family: Arial; padding: 20px; background-color: #f4f4f4; }
        h2 { color: #2b6cb0; }
        button {
            padding: 14px 30px;
            font-size: 16px;
            background-color: #2b6cb0;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        button:hover { background-color: #1a4d80; }
    </style>
</head>
<body>
    <h2>📤 Upload Excel File for Processing</h2>
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="excel_file" accept=".xlsx" required>
        <button type="submit">▶ Process and Download</button>
    </form>
</body>
</html>
"""

# --------------------------
# Utility Functions
# --------------------------
def normalize(text):
    """Normalize text for flexible matching."""
    return re.sub(r'[^A-Z0-9]', '', str(text).upper())

def find_col(df, keyword):
    """Find column by keyword match (case-insensitive, ignores spaces)."""
    keyword = normalize(keyword)
    for col in df.columns:
        if keyword in normalize(col):
            return col
    return None

# --------------------------
# Flask Route
# --------------------------
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files.get('excel_file')
        if not file:
            return "❌ Please upload a valid Excel file."

        filename = secure_filename(file.filename)
        input_path = os.path.join(UPLOAD_FOLDER, filename)
        output_path = os.path.join(OUTPUT_FOLDER, f"Processed_{filename}")
        file.save(input_path)

        try:
            df = pd.read_excel(input_path, engine='openpyxl')
            amt_cols = []

            # --- Product mapping for your Excel ---
            product_configs = [
                {"name": "GD 1 Ltr", "num_val": 16},
                {"name": "GD 5 Ltr", "num_val": 4},
                {"name": "GD15 Ltr", "num_val": 1},
                {"name": "GD 15 Kg", "num_val": 1},
            ]

            # --- Step 1: Add calculated columns at the END ---
            for product in product_configs:
                qty_col = find_col(df, product["name"])
                if qty_col:
                    price_col = find_col(df, f"{product['name']} Price")
                    suffix = normalize(product["name"])
                    num_val = product["num_val"]

                    df[f"Num_{suffix}"] = df[qty_col].apply(lambda x: num_val if pd.notna(x) and x != 0 else pd.NA)
                    df[f"Sub_{suffix}"] = df[qty_col] * df[f"Num_{suffix}"]
                    df[f"AMT_{suffix}"] = df[f"Sub_{suffix}"] * df[price_col] if price_col else pd.NA
                    amt_cols.append(f"AMT_{suffix}")

            # --- Step 2: Add TOTAL AMOUNT at the very end ---
            if amt_cols:
                df["TOTAL AMOUNT"] = df[amt_cols].sum(axis=1, skipna=True)
            else:
                df["TOTAL AMOUNT"] = ""

            # --- Step 3: Save without changing any original columns ---
            df.to_excel(output_path, index=False)

            # --- Step 4: Add color highlights ---
            wb = load_workbook(output_path)
            ws = wb.active

            blue = PatternFill(start_color="BBDEFB", end_color="BBDEFB", fill_type="solid")   # Sub/Price
            yellow = PatternFill(start_color="FFF9C4", end_color="FFF9C4", fill_type="solid") # AMT
            green = PatternFill(start_color="C1FF83", end_color="C1FF83", fill_type="solid")  # TOTAL

            for col in ws.iter_cols(min_row=1, max_row=1):
                header = str(col[0].value).upper()
                col_letter = get_column_letter(col[0].col_idx)

                if header.startswith("SUB_") or "PRICE" in header:
                    for r in range(2, ws.max_row + 1):
                        if ws[f"{col_letter}{r}"].value not in (None, "", 0):
                            ws[f"{col_letter}{r}"].fill = blue
                elif header.startswith("AMT_"):
                    for r in range(2, ws.max_row + 1):
                        if ws[f"{col_letter}{r}"].value not in (None, "", 0):
                            ws[f"{col_letter}{r}"].fill = yellow
                elif header == "TOTAL AMOUNT":
                    for r in range(2, ws.max_row + 1):
                        ws[f"{col_letter}{r}"].fill = green

            wb.save(output_path)
            return send_file(output_path, as_attachment=True)

        except Exception as e:
            return f"❌ Error: {e}"

    return render_template_string(HTML_FORM)

if __name__ == '__main__':
    app.run(debug=True)
