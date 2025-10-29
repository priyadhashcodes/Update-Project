from flask import Flask, request, send_file, render_template_string
import pandas as pd
import io

app = Flask(__name__)

# Column mapping rules
COLUMN_MAP = {
    "Collection Date": ("B", "Collected Date"),
    "Company Code": ("STATIC", "RPP-CMP-1"),
    "Client Code": ("STATIC", "RPP-CLT-1"),
    "FC Code": ("STATIC", "MSPT"),
    "Store Code": ("J", "Retailer Code"),
    "Invoice No": ("M", "Invoice Number"),
    "Collected Amount": ("P", "Collected Amount"),
    "Collection Mode (Cash,Cheque,UPI,NEFT,Online)": ("Q", "Collected Mode"),
    "Ref No.": ("T", "Reference Number"),
    "Due Date": ("EMPTY", ""),
    "Bank ID": ("S", "Bank"),
    "Remark": ("EMPTY", ""),
    "System Ref No.": ("EMPTY", "")
}

final_file_cache = None  # Store processed file in memory

# HTML for upload page
UPLOAD_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Collection Report</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {
            background: linear-gradient(to right, #74ebd5, #ACB6E5);
            font-family: Arial, sans-serif;
        }
        .container {
            margin-top: 100px;
            max-width: 600px;
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0px 4px 20px rgba(0,0,0,0.2);
        }
        h2 {
            text-align: center;
            font-weight: bold;
            color: #333;
        }
        .btn-custom {
            background-color: #4CAF50;
            color: white;
            font-weight: bold;
            width: 100%;
        }
        .btn-custom:hover {
            background-color: #45a049;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>Collection Report</h2>
        <form action="/process" method="post" enctype="multipart/form-data">
            <div class="mb-3">
                <!--<label class="form-label">Excel File</label>-->
                <input type="file" class="form-control" name="sample_file" accept=".xlsx,.xls" required>
            </div>
            <button type="submit" class="btn btn-custom">Upload & Process</button>
        </form>
    </div>
</body>
</html>
"""

# HTML for preview page
PREVIEW_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Preview Final File</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {
            background: #f4f4f4;
            font-family: Arial, sans-serif;
        }
        .container {
            margin-top: 50px;
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
        }
        h2 {
            text-align: center;
            font-weight: bold;
        }
        .table {
            margin-top: 20px;
        }
        .btn-download {
            background-color: #007BFF;
            color: white;
            font-weight: bold;
        }
        .btn-download:hover {
            background-color: #0056b3;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>Preview - Main Final File</h2>
        <div class="table-responsive">
            {{ table_html | safe }}
        </div>
        <div class="text-center mt-4">
            <a href="/download" class="btn btn-download">Download Excel</a>
        </div>
    </div>
</body>
</html>
"""


@app.route("/")
def upload_form():
    return render_template_string(UPLOAD_HTML)


@app.route("/process", methods=["POST"])
def process_file():
    global final_file_cache
    file = request.files["sample_file"]
    sample_df = pd.read_excel(file)

    # Create final DataFrame
    final_df = pd.DataFrame()
    for final_col, (source_type, source_name) in COLUMN_MAP.items():
        if source_type == "STATIC":
            final_df[final_col] = [source_name] * len(sample_df)
        elif source_type == "EMPTY":
            final_df[final_col] = ""
        else:
            if source_name in sample_df.columns:
                final_df[final_col] = sample_df[source_name]
            else:
                final_df[final_col] = ""

    # Save to memory
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        final_df.to_excel(writer, index=False, sheet_name="Final File")
    output.seek(0)
    final_file_cache = output

    # Preview HTML (first 10 rows)
    preview_html = final_df.head(10).to_html(classes="table table-bordered table-striped", index=False)
    return render_template_string(PREVIEW_HTML, table_html=preview_html)


@app.route("/download")
def download_file():
    if final_file_cache:
        final_file_cache.seek(0)
        return send_file(
            final_file_cache,
            as_attachment=True,
            download_name="main_final_file.xlsx",
            mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
    return "No file processed yet", 400


if __name__ == "__main__":
    app.run(debug=True)
