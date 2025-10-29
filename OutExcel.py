from flask import Flask, render_template, request, send_file
import pandas as pd
import os
import re
from werkzeug.utils import secure_filename

app = Flask(__name__, template_folder='Tem')

# Set absolute paths for file storage
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'temp', 'uploads')
OUTPUT_FOLDER = os.path.join(BASE_DIR, 'temp', 'outputs')

# Ensure folders exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Clean sheet name to avoid invalid Excel characters
def sanitize_sheet_name(name):
    return re.sub(r'[:\\/?*\[\]]', '-', str(name)).strip()[:31] or "Blank"

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        excel_file = request.files['excel_file']
        sheet_name = request.form.get('sheet_name') or 0
        column_number = request.form.get('column_number')

        if not excel_file or not column_number:
            return "❌ Please provide both Excel file and column number."

        try:
            column_number = int(column_number)

            # Save uploaded file
            file_path = os.path.join(UPLOAD_FOLDER, secure_filename(excel_file.filename))
            excel_file.save(file_path)

            # ✅ Read Excel file using openpyxl engine
            df = pd.read_excel(file_path, sheet_name=sheet_name, engine='openpyxl')

            # Clean column names
            df.columns = df.columns.astype(str).str.strip().str.replace('\u00A0', ' ', regex=True)

            if column_number < 1 or column_number > len(df.columns):
                return "❌ Invalid column number."

            split_column = df.columns[column_number - 1]
            df[split_column] = df[split_column].astype(str).str.strip()

            output_path = os.path.join(OUTPUT_FOLDER, 'split_output.xlsx')

            # Write original and split sheets into new file
            with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Main')
                for name, group in df.groupby(split_column):
                    safe_name = sanitize_sheet_name(name)
                    group.to_excel(writer, index=False, sheet_name=safe_name)

            return send_file(output_path, as_attachment=True)

        except Exception as e:
            return f"❌ Error: {e}"

    return render_template('Data.html')

if __name__ == '__main__':
    app.run(debug=True)
