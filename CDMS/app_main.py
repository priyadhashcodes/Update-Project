# app_main.py
from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
from data_processor import process_excel
import os
import pandas as pd

app = Flask(__name__)
app.secret_key = 'your_secret_key'

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
OUTPUT_FILE = os.path.join(UPLOAD_FOLDER, "processed_output.xlsx")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

VALID_USERS = {'admin': 'password123'}

@app.route('/', methods=['GET', 'POST'])
def login():
    if session.get('logged_in'):
        return redirect(url_for('upload'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if VALID_USERS.get(username) == password:
            session['logged_in'] = True
            return redirect(url_for('upload'))
        flash('Invalid username or password')

    return render_template('login_page.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    data = None
    if request.method == 'POST':
        file = request.files.get('excel_file')
        if file:
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)
            data = process_excel(filepath)
            df = pd.DataFrame(data)
            df.to_excel(OUTPUT_FILE, index=False)

    return render_template('upload_page.html', data=data)

@app.route('/download')
def download():
    if not os.path.exists(OUTPUT_FILE):
        return "No processed file found."
    return send_file(OUTPUT_FILE, as_attachment=True)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
