from flask import Flask, request, jsonify, render_template, redirect, url_for, session
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import traceback

app = Flask(__name__)
app.secret_key = 'your-secret-key'  # required for session management

# Function to connect to Google Sheet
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

# Login Page
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'admin' and password == 'password':  # change this to your actual credentials
            session['logged_in'] = True
            return redirect(url_for('form'))
        else:
            return render_template('login.html', error='Invalid username or password')
    return render_template('login.html')

# Form Page (after login)
@app.route('/form')
def form():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('form.html')

# Submit Form (AJAX POST)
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

# Logout route
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
