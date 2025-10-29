from flask import Flask, request, render_template_string, send_file
import pandas as pd
import os
from openpyxl.styles import PatternFill, Font
import matplotlib.pyplot as plt

app = Flask(__name__)

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

STEP1_FILE = os.path.join(BASE_DIR, "Step1_Output.xlsx")
STEP2_FILE = os.path.join(BASE_DIR, "Final_Output.xlsx")
PREVIEW_IMG = os.path.join(BASE_DIR, "static", "final_preview.png")

'''
STEP1_FILE = "Step1_Output.xlsx"
STEP2_FILE = "Final_Output.xlsx"
PREVIEW_IMG = "static/final_preview.png"'''

# ---------------- UI ----------------
HTML_PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Ledger Processor</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
  <style>
    body { background-color: #f9fafc; }
    .container { max-width: 650px; margin-top: 60px; }
    .card { border-radius: 12px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
    .btn { border-radius: 8px; }
    h2 { font-weight: bold; }
  </style>
</head>
<body>
<div class="container">
  <div class="card p-4">
    <h2 class="text-center text-primary">📊 Ledger File Processor</h2>
    <p class="text-muted text-center">Filter & Convert</p>
    <hr>

    <!-- Step 1 -->
    <h5>Step 1: Upload Ledger File</h5>
    <form method="post" enctype="multipart/form-data" action="/step1" class="mb-3">
      <input type="file" name="file" class="form-control mb-2" required>
      <button type="submit" class="btn btn-success w-100">Upload & Filter (HUL New Manual Bill)</button>
    </form>
    <hr>

    <!-- Step 2 -->
    <h5>Step 2: Convert Columns to Final Format</h5>
    <form method="post" action="/step2">
      <button type="submit" class="btn btn-primary w-100">Convert & View Final Output</button>
    </form>
  </div>
</div>
</body>
</html>
"""



@app.route("/")
def index():
    return render_template_string(HTML_PAGE)

# ---------------- Step 1 ----------------
@app.route("/step1", methods=["POST"])
def step1():
    file = request.files["file"]
    if file.filename == "":
        return "No file uploaded", 400

    filename = file.filename.lower()

    # Read file with proper handling
    if filename.endswith(".csv") or filename.endswith(".txt"):
        try:
            df = pd.read_csv(file, sep="\t", encoding="utf-8")
        except UnicodeDecodeError:
            df = pd.read_csv(file, sep="\t", encoding="cp1252")
    elif filename.endswith((".xls", ".xlsx")):
        df = pd.read_excel(file)
    else:
        return "Unsupported file format. Please upload CSV, TXT, or Excel.", 400

    # Check required columns
    required_cols = ["Date", "Document Details", "Reference", "Debit (Rs)."]
    for col in required_cols:
        if col not in df.columns:
            return f"Missing required column: {col}", 400

    # Filter only "HUL New Manual Bill"
    df_filtered = df[df["Document Details"] == "HUL New Manual Bill"].copy()

    # Keep required columns
    df_filtered = df_filtered[["Date", "Document Details", "Reference", "Debit (Rs)."]]

    # Add extra blank columns
    df_filtered["RS CODE"] = ""
    df_filtered["FC Name"] = ""

    # Save Step1 output
    df_filtered.to_excel(STEP1_FILE, index=False)

    return send_file(STEP1_FILE, as_attachment=True)

# ---------------- Step 2 ----------------
@app.route("/step2", methods=["POST"])
def step2():
    if not os.path.exists(STEP1_FILE):
        return "Step 1 not done yet. Please upload Ledger file first.", 400

    # Load Step1 output
    df = pd.read_excel(STEP1_FILE)

    # Rename columns for final output
    df.rename(columns={
        "Date": "Inv. Date",
        "Reference": "Inv. No.",
        "Debit (Rs).": "Inv. Value",
        "FC Name": "FC NAME"
    }, inplace=True)

    # Replace NaN with empty strings for both Excel & preview
    df = df.fillna("")

    # Save styled Excel
    with pd.ExcelWriter(STEP2_FILE, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Sheet1")
        worksheet = writer.sheets["Sheet1"]

        # Header + value styles
        header_fill = PatternFill(start_color="4F81BD", end_color="4F81BD", fill_type="solid")  # Blue
        header_font = Font(bold=True, color="FFFFFF")
        value_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")  # Light blue

        for col_num, col_name in enumerate(df.columns, 1):
            cell = worksheet.cell(row=1, column=col_num)
            cell.fill = header_fill
            cell.font = header_font
            for row_num in range(2, len(df) + 2):
                worksheet.cell(row=row_num, column=col_num).fill = value_fill

        # Auto column width
        for col in worksheet.columns:
            max_length = 0
            col_letter = col[0].column_letter
            for cell in col:
                if cell.value:
                    max_length = max(max_length, len(str(cell.value)))
            worksheet.column_dimensions[col_letter].width = max_length + 3

    # --- Create styled preview image ---
    os.makedirs("static", exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, len(df) * 0.6 + 1))
    ax.axis("off")
    table = ax.table(cellText=df.values, colLabels=df.columns, loc="center", cellLoc="center")
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1.2, 1.2)

    # Header color
    for col_idx in range(len(df.columns)):
        cell = table[(0, col_idx)]
        cell.set_facecolor("#4F81BD")
        cell.set_text_props(color="w", weight="bold")

    # Value colors
    for row_idx in range(1, len(df) + 1):
        for col_idx in range(len(df.columns)):
            cell = table[(row_idx, col_idx)]
            cell.set_facecolor("#D9E1F2")

    fig.savefig(PREVIEW_IMG, bbox_inches="tight", dpi=150)
    plt.close(fig)

    # Redirect to preview page
    return render_template_string("""
    <div style="text-align:center; margin-top:30px;">
      <h2>✅ Final Output Generated</h2>
      <a href="/download_excel" class="btn btn-success">⬇ Download Excel</a>
      <hr>
      <h3>📷 Preview of Final Output</h3>
      <img src="/static/final_preview.png" style="max-width:90%; border:1px solid #ccc; border-radius:10px; margin:10px;">
      <br>
      <a href="/download_image" class="btn btn-primary mt-3">⬇ Download Image</a>
    </div>
    """)

@app.route("/download_excel")
def download_excel():
    return send_file(STEP2_FILE, as_attachment=True)

@app.route("/download_image")
def download_image():
    return send_file(PREVIEW_IMG, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)