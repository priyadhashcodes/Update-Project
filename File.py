from flask import Flask, request, send_file, render_template_string
import pandas as pd
import os
from werkzeug.utils import secure_filename
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from openpyxl.utils import get_column_letter

app = Flask(__name__)

UPLOAD_FOLDER = '/home/Ripplr/mysite/uploads'
OUTPUT_FOLDER = '/home/Ripplr/mysite/outputs'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

HTML_FORM = """
<!DOCTYPE html>
<html>
<head>
    <title>Upload Excel File and Process</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: white;
            padding: 30px;
        }
        h2 {
            font-size: 24px;
            color: black;
        }
        .upload-box {
            margin-top: 20px;
        }
        label {
            font-weight: bold;
            margin-top: 10px;
        }
        input[type="file"] {
            margin-top: 10px;
        }
        button {
            margin-top: 20px;
            padding: 12px 30px;
            font-size: 16px;
            background-color: #007bff;
            color: white;
            border: none;
            cursor: pointer;
            border-radius: 5px;
        }
        button:hover {
            background-color: #0056b3;
        }
    </style>
</head>
<body>
    <h2>📁 Upload Excel File to Process</h2>
    <form method="POST" enctype="multipart/form-data">
        <div class="upload-box">
            <label>Excel File:</label><br>
            <input type="file" name="excel_file" accept=".xlsx" required><br><br>
            <button type="submit">▶ Process Now</button>
        </div>
    </form>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files.get('excel_file')
        if not file:
            return "❌ Please upload a valid Excel file."

        filename = secure_filename(file.filename)
        input_path = os.path.join(UPLOAD_FOLDER, filename)
        output_path = os.path.join(OUTPUT_FOLDER, "Billing_Output_Final.xlsx")
        file.save(input_path)

        try:
            df = pd.read_excel(input_path, engine='openpyxl')
            df = df[[col for col in df.columns if "VALUE" not in str(col).upper()]]
            original_df = df.copy()

            product_config = [
                {"qty_col": "GD 1 Ltr", "price_col": "Price", "num": 16, "suffix": "1L"},
                {"qty_col": "GD 5 Ltr", "price_col": "Price.1", "num": 4, "suffix": "5L"},
                {"qty_col": "GD15 Ltr", "price_col": "Price.2", "num": 1, "suffix": "15L"},
                {"qty_col": "GD 15 Kg", "price_col": "Price.3", "num": 1, "suffix": "15KG"},
            ]

            strict_key_cols = ["Outlet Name", "CODE", "Phone", "GST", "Area", "Sales Man", "Order Date"]
            strict_key_present = [col for col in strict_key_cols if col in df.columns]
            valid_mask = df[strict_key_present].notna().any(axis=1)

            product_block = []
            for cfg in product_config:
                qty, price, suffix, num = cfg["qty_col"], cfg["price_col"], cfg["suffix"], cfg["num"]
                if qty in df.columns and price in df.columns:
                    df[f"Num_{suffix}"] = pd.NA
                    df[f"Sub_{suffix}"] = pd.NA
                    df[f"AMT_{suffix}"] = pd.NA
                    df.loc[valid_mask, f"Num_{suffix}"] = num
                    df.loc[valid_mask, f"Sub_{suffix}"] = df.loc[valid_mask, qty].astype(float) * num
                    df.loc[valid_mask, f"AMT_{suffix}"] = df.loc[valid_mask, f"Sub_{suffix}"] * df.loc[valid_mask, price]
                    product_block += [qty, f"Num_{suffix}", f"Sub_{suffix}", price, f"AMT_{suffix}"]

            fixed_order = ["S.No", "Outlet Name", "CODE", "Phone", "GST", "Area", "Sales Man", "Order Date"]
            fixed_cols = [col for col in fixed_order if col in df.columns]
            final_cols = fixed_cols + [col for col in product_block if col in df.columns]

            # Insert additional columns (if any)
            if "Area" in final_cols:
                insert_index = final_cols.index("Area") + 1
            elif "GST" in final_cols:
                insert_index = final_cols.index("GST") + 1
            else:
                insert_index = len(final_cols)

            for col in original_df.columns:
                if col not in final_cols:
                    values = original_df[col].replace("", pd.NA).dropna()
                    if not values.empty and (values.astype(str) != "0").any():
                        final_cols.insert(insert_index, col)
                        insert_index += 1

            # 🔁 Move TOTAL AMOUNT right after AMT_15KG
            for total_col in df.columns:
                if "TOTAL" in total_col.upper() and "AMOUNT" in total_col.upper():
                    if total_col in final_cols:
                        final_cols.remove(total_col)
                        if "AMT_15KG" in final_cols:
                            idx = final_cols.index("AMT_15KG")
                            final_cols.insert(idx + 1, total_col)
                        else:
                            final_cols.append(total_col)

            df_final = df.dropna(subset=strict_key_present, how='all')
            if "Phone" in df_final.columns:
                df_final.loc[:, "Phone"] = df_final["Phone"].apply(lambda x: str(int(x)) if pd.notna(x) else "")

            df_final = df_final.reindex(columns=[col for col in final_cols if col in df.columns])
            df_final.to_excel(output_path, index=False)

            # Excel formatting
            wb = load_workbook(output_path)
            ws = wb.active

            yellow = PatternFill(start_color="FFF9C4", end_color="FFF9C4", fill_type="solid")
            blue = PatternFill(start_color="BBDEFB", end_color="BBDEFB", fill_type="solid")
            green = PatternFill(start_color="c1ff83", end_color="c1ff83", fill_type="solid")

            for col in ws.iter_cols(min_row=1, max_row=1):
                for cell in col:
                    header = str(cell.value)
                    col_letter = get_column_letter(cell.col_idx)
                    if header.startswith("AMT_"):
                        for r in range(2, ws.max_row + 1):
                            ws[f"{col_letter}{r}"].fill = yellow
                    elif header.startswith("Sub_") or header.startswith("Price"):
                        for r in range(2, ws.max_row + 1):
                            ws[f"{col_letter}{r}"].fill = blue
                    elif "TOTAL" in header.upper() and "AMOUNT" in header.upper():
                        for r in range(2, ws.max_row + 1):
                            ws[f"{col_letter}{r}"].fill = green

            # Hide internal columns
            hide_cols = ["GD 1 Ltr", "Num_1L", "GD 5 Ltr", "Num_5L", "GD15 Ltr", "Num_15L", "GD 15 Kg", "Num_15KG"]
            header_row = next(ws.iter_rows(min_row=1, max_row=1))
            for cell in header_row:
                if cell.value in hide_cols:
                    col_letter = get_column_letter(cell.column)
                    ws.column_dimensions[col_letter].hidden = True

            wb.save(output_path)
            return send_file(output_path, as_attachment=True)

        except Exception as e:
            return f"❌ Error: {e}"

    return render_template_string(HTML_FORM)

if __name__ == '__main__':
    app.run(debug=True)
