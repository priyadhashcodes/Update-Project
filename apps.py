from flask import Flask, render_template, request, redirect, url_for, jsonify
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import traceback

app = Flask(__name__)

# Dummy credentials for login
USERNAME = 'admin'
PASSWORD = 'password123'

# Google Sheets setup
def get_google_sheet():
    scope = [
        "https://spreadsheets.google.com/feeds",
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive.file",
        "https://www.googleapis.com/auth/drive"
    ]
    creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
    client = gspread.authorize(creds)
    sheet = client.open_by_key("16-gGuuTMwfWYaQxGxBlrMQtSj0ougX3qJ3X7PLGERUc").sheet1
    return sheet

# ------------------ ROUTES ------------------

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    if username == USERNAME and password == PASSWORD:
        return redirect(url_for('welcome', name=username))
    else:
        return "Invalid credentials. Please try again."

@app.route('/welcome/<name>')
def welcome(name):
    return render_template('form.html', name=name)

@app.route('/submit-form', methods=['POST'])
def submit_form():
    try:
        data = request.get_json()
        print("Received:", data)

        sheet = get_google_sheet()

        row = [
            data.get('outletName', ''),
            data.get('outletCode', ''),
            data.get('area', ''),
            data.get('phone', ''),
            data.get('gst', ''),
            data.get('salesman', ''),
            data.get('orderDate', ''),
            data.get('totalQty', ''),
            data.get('totalAmount', ''),
            data.get('gd1Value', ''),
            data.get('gd5Value', ''),
            data.get('gd15Value', ''),
            data.get('gd15KgValue', ''),
            data.get('gdHalfValue', ''),
            data.get('soopValue', '')
        ]

        sheet.append_row(row)
        return jsonify({"status": "success", "message": "Data added to Google Sheet"})

    except Exception as e:
        print("Error:", e)
        traceback.print_exc()
        return jsonify({"status": "error", "message": str(e)}), 500

# ------------------ MAIN ------------------

if __name__ == '__main__':
    app.run(debug=True)
