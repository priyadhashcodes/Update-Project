from flask import Flask, request, render_template_string, send_file
import pandas as pd
import os
import logging
from werkzeug.utils import secure_filename

# Optional: dataframe_image may not work on some hosts; we try it and fall back to matplotlib.
try:
    import dataframe_image as dfi
    HAS_DFI = True
except Exception:
    HAS_DFI = False

# -------------------- App setup --------------------
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024  # 25 MB, adjust if needed
BASE_DIR = app.root_path

UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FILE_1 = os.path.join(BASE_DIR, "final_output.xlsx")
OUTPUT_FILE_2 = os.path.join(BASE_DIR, "final_output_short.xlsx")
OUTPUT_FILE_3 = os.path.join(BASE_DIR, "final_output_invoice.xlsx")
OUTPUT_IMG    = os.path.join(BASE_DIR, "invoice_preview.png")

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Logging
logging.basicConfig(
    filename=os.path.join(BASE_DIR, "app.log"),
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# -------------------- HTML --------------------
UPLOAD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Ledger Upload</title>
  <style>
    body { font-family: Arial, sans-serif; background:#f4f7fb; display:flex; justify-content:center; align-items:center; min-height:100vh; margin:0; }
    .container { background:#fff; padding:30px; border-radius:15px; box-shadow:0 4px 12px rgba(0,0,0,.1); max-width:520px; width:100%; text-align:center; }
    h2 { color:#333; margin-bottom:20px; }
    .upload-box { border:2px dashed #4CAF50; padding:25px; border-radius:10px; margin-bottom:20px; background:#f9fff9; }
    input[type="file"] { display:none; }
    label { display:inline-block; background:#4CAF50; color:#fff; padding:10px 18px; border-radius:8px; cursor:pointer; transition:.3s; }
    label:hover { background:#45a049; }
    button { background:#2196F3; color:#fff; padding:10px 20px; border:none; border-radius:8px; cursor:pointer; font-size:15px; margin-top:10px; transition:.3s; }
    button:hover { background:#1976D2; }
    .status { margin-top:20px; padding:10px; border-radius:8px; background:#e8f5e9; color:#2e7d32; font-weight:bold; }
    .links { margin-top:20px; text-align:left; }
    .links a { display:block; color:#2196F3; text-decoration:none; margin:8px 0; font-weight:bold; transition:.3s; }
    .links a:hover { text-decoration:underline; }
    .error { margin-top:20px; padding:10px; border-radius:8px; background:#ffebee; color:#c62828; font-weight:bold; }
  </style>
</head>
<body>
  <div class="container">
    <h2>📂 Upload Ledger Files</h2>
    <form method="post" enctype="multipart/form-data">
      <div class="upload-box">
        <input type="file" id="fileInput" name="files" multiple required>
        <label for="fileInput">Choose Files</label>
        <p id="fileName">No file chosen</p>
      </div>
      <button type="submit">Upload & Process</button>
    </form>

    {% if download1 %}
      <div class="status">✅ Processing Complete</div>
      <div class="links">
        <a href="{{ download1 }}">⬇ Download Full File</a>
        <a href="{{ download2 }}">⬇ Download Short File</a>
        <a href="{{ download3 }}">⬇ Download Invoice File</a>
        <a href="{{ download4 }}">⬇ Download Invoice Image</a>
      </div>
    {% endif %}

    {% if error %}
      <div class="error">❌ {{ error }}</div>
    {% endif %}
  </div>

  <script>
    const fileInput = document.getElementById('fileInput');
    const fileName = document.getElementById('fileName');
    fileInput.addEventListener('change', () => {
      if (fileInput.files.length > 0) {
        fileName.textContent = Array.from(fileInput.files).map(f => f.name).join(", ");
      } else {
        fileName.textContent = "No file chosen";
      }
    });
  </script>
</body>
</html>
"""

# -------------------- Utilities --------------------
def safe_read_file(path: str):
    """Read file safely as CSV or Excel, with robust fallbacks."""
    try:
        lower = path.lower()
        if lower.endswith(".csv"):
            return pd.read_csv(path)
        elif lower.endswith(".xlsx"):
            return pd.read_excel(path, engine="openpyxl")
        elif lower.endswith(".xls"):
            # xlrd only supports .xls (not .xlsx)
            return pd.read_excel(path, engine="xlrd")
        else:
            # heuristic CSV fallback with automatic delimiter detection
            return pd.read_csv(path, sep=None, engine="python")
    except Exception as e:
        app.logger.exception(f"Failed reading {path}: {e}")
        return None

def export_df_png(df: pd.DataFrame, out_path: str):
    """Try dataframe_image, else fall back to matplotlib."""
    df = df.fillna("")
    # Try dataframe_image first (if available)
    if HAS_DFI:
        try:
            dfi.export(df, out_path)
            return
        except Exception as e:
            app.logger.exception(f"dataframe_image export failed: {e}")
    # Fallback: matplotlib table render
    try:
        import matplotlib.pyplot as plt
        fig, ax = plt.subplots()
        ax.axis("off")
        # Convert to strings so everything renders
        table = ax.table(
            cellText=df.astype(str).values,
            colLabels=df.columns.astype(str).tolist(),
            loc="center",
        )
        table.auto_set_font_size(False)
        table.set_fontsize(8)
        table.scale(1, 1.2)
        fig.tight_layout()
        fig.savefig(out_path, dpi=200, bbox_inches="tight", pad_inches=0.1)
        plt.close(fig)
    except Exception as e:
        app.logger.exception(f"matplotlib export failed: {e}")
        # As a last resort: create a tiny placeholder PNG
        with open(out_path, "wb") as f:
            f.write(b"")  # empty file so /download doesn't 500

def process_files(file_paths):
    dfs = []
    for path in file_paths:
        df = safe_read_file(path)
        if df is not None and not df.empty:
            dfs.append(df)

    if not dfs:
        raise ValueError("No valid files to process. Please upload proper CSV/XLS/XLSX files.")

    final_df = pd.concat(dfs, ignore_index=True)

    # Keep only HUL New Manual Bill (if the column exists)
    if "Document Details" in final_df.columns:
        final_df = final_df[
            final_df["Document Details"].astype(str).str.contains(
                "HUL New Manual Bill", case=False, na=False
            )
        ]

    # -------- File 1 (Full original) --------
    final_df.to_excel(OUTPUT_FILE_1, index=False)

    # -------- File 2 (Short format) --------
    if set(["Date", "Document Details", "Reference", "Debit (Rs)."]).issubset(final_df.columns):
        short_df = final_df[["Date", "Document Details", "Reference", "Debit (Rs)."]].copy()
        short_df["RC CODE"] = ""
        short_df["FC NAME"] = ""
        short_df.to_excel(OUTPUT_FILE_2, index=False)

    # -------- File 3 (Invoice format + image) --------
    if set(["Date", "Document Details", "Reference", "Debit (Rs)."]).issubset(final_df.columns):
        invoice_df = final_df[["Date", "Document Details", "Reference", "Debit (Rs)."]].copy()
        invoice_df.rename(
            columns={"Date": "Inv. Date", "Reference": "Inv. No.", "Debit (Rs).": "Inv. Value"},
            inplace=True,
        )
        invoice_df["RS CODE"] = ""
        invoice_df["FC NAME"] = ""

        # Drop accidental header rows
        invoice_df = invoice_df[invoice_df["Inv. Date"].astype(str).str.lower() != "date"]

        # Save Excel
        invoice_df.to_excel(OUTPUT_FILE_3, index=False)

        # Save Image (with fallback)
        export_df_png(invoice_df, OUTPUT_IMG)

    return OUTPUT_FILE_1, OUTPUT_FILE_2, OUTPUT_FILE_3, OUTPUT_IMG

# -------------------- Routes --------------------
@app.route("/", methods=["GET", "POST"])
def upload_files():
    if request.method == "POST":
        try:
            uploaded_files = request.files.getlist("files")
            if not uploaded_files:
                return render_template_string(UPLOAD_HTML, error="No files uploaded.")

            saved_paths = []
            for file in uploaded_files:
                if not file or not file.filename:
                    continue
                filename = secure_filename(file.filename)
                path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
                file.save(path)
                saved_paths.append(path)

            if not saved_paths:
                return render_template_string(UPLOAD_HTML, error="No valid files were provided.")

            process_files(saved_paths)

            return render_template_string(
                UPLOAD_HTML,
                download1="/download/1",
                download2="/download/2",
                download3="/download/3",
                download4="/download/4",
            )
        except Exception as e:
            app.logger.exception(f"Processing failed: {e}")
            return render_template_string(UPLOAD_HTML, error=f"Processing failed: {e}")

    return render_template_string(UPLOAD_HTML)

@app.route("/download/<int:file_id>")
def download_file(file_id):
    try:
        if file_id == 1:
            path = OUTPUT_FILE_1
        elif file_id == 2:
            path = OUTPUT_FILE_2
        elif file_id == 3:
            path = OUTPUT_FILE_3
        elif file_id == 4:
            path = OUTPUT_IMG
        else:
            return "Invalid file request", 400

        if not os.path.exists(path):
            return f"Requested file not found on server: {os.path.basename(path)}", 404

        return send_file(path, as_attachment=True)
    except Exception as e:
        app.logger.exception(f"Download failed: {e}")
        return f"Download failed: {e}", 500

@app.route("/ping")
def ping():
    return "pong"

if __name__ == "__main__":
    # For local testing only
    app.run(debug=True)
