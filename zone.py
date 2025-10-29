from flask import Flask, render_template_string, request, redirect, url_for, flash
import gspread
from google.oauth2.service_account import Credentials
import os

app = Flask(__name__)
app.secret_key = "secret123"

# ---------------- Google Sheets Setup ----------------
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SERVICE_ACCOUNT_FILE = os.path.join(os.path.dirname(__file__), "service_account.json")
SHEET_ID = "1FWcRamFpDZ31oh1PcU6_6byuyN3j3p1u71jNfT1G_Fg"
SHEET_NAME = "Data"

        try:
            creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
            gc = gspread.authorize(creds)
            sheet = gc.open_by_key(SHEET_ID).worksheet(SHEET_NAME)
        except Exception as e:
            sheet = None
            print(f"⚠️ Google Sheets not connected: {e}")

        # ---------------- Manual Headers ----------------
        headers = [
            "Zone", "Month", "Date", "Bill No", "Type", "FOC", "FBO Name", "Location",
            "FSO Name", "District", "Qty Kg", "Cost/Kg", "Total Amount", "Vehicle",
            "Executive", "Paid/Np", "Enrollment By", "Phone No", "Address"
        ]

        # ---------------- Dummy Login Credentials ----------------
        USERNAME = 'Aruna'
        PASSWORD = 'Aruna@229'

        # ---------------- Login Page Template ----------------
        LOGIN_TEMPLATE = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Login</title>
            <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap" rel="stylesheet">
            <style>
                body {
                    font-family: 'Roboto', sans-serif;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    min-height: 100vh;
                    #background: linear-gradient(135deg, #74ebd5 0%, #ACB6E5 100%);
                    
                    background: url("{{ url_for('static', filename='dp.jpg') }}") no-repeat center center;            
                    background-size: cover;
                    margin: 0;
                }
                
                .login-container {
                    background: #ffffff;
                    padding: 50px 40px;
                    border-radius: 20px;
                    box-shadow: 0 15px 50px rgba(0,0,0,0.2);
                    width: 350px;
                }
                h1 {
                    text-align: center;
                    color: #333333;
                    margin-bottom: 30px;
                    font-size: 2em;
                }
                label {
                    display: block;
                    margin-bottom: 5px;
                    font-weight: 600;
                }
                input {
                    width: 100%;
                    padding: 12px;
                    margin-bottom: 20px;
                    border-radius: 10px;
                    border: 1px solid #ccc;
                    font-size: 14px;
                }
                button {
                    width: 100%;
                    padding: 14px;
                    border: none;
                    border-radius: 12px;
                    background-color: #1a73e8;
                    color: white;
                    font-size: 16px;
                    font-weight: bold;
                    cursor: pointer;
                    transition: all 0.3s ease;
                }
                button:hover {
                    background-color: #1669c1;
                }
                .flash {
                    text-align: center;
                    font-weight: bold;
                    color: red;
                    margin-top: 15px;
                }
            </style>
        </head>
        <body>
            <div class="login-container">
                <h1>Login</h1>
                <form method="POST" action="/login">
                    <label>Username</label>
                    <input type="text" name="username" required>
                    <label>Password</label>
                    <input type="password" name="password" required>
                    <button type="submit">Login</button>
                </form>
                {% with messages = get_flashed_messages() %}
                  {% if messages %}
                    <div class="flash">
                      {% for msg in messages %}
                        <p>{{ msg }}</p>
                      {% endfor %}
                    </div>
                  {% endif %}
                {% endwith %}
            </div>
        </body>
        </html>
        """

        # ---------------- Sales Entry Template ----------------
        SALES_TEMPLATE = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Daily Sales Entry Form</title>
            <link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;700&display=swap" rel="stylesheet">
            <style>
                body {
                    font-family: 'Roboto', sans-serif;
                    margin: 0;
                    padding: 0;
                    background: linear-gradient(135deg, #74ebd5 0%, #ACB6E5 100%);
                    min-height: 100vh;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                }
                .container {
                    background-color: #ffffff;
                    padding: 50px 40px;
                    border-radius: 20px;
                    box-shadow: 0 15px 50px rgba(0,0,0,0.2);
                    width: 90%;
                    max-width: 1000px;
                }
                h1 {
                    text-align: center;
                    color: #333333;
                    margin-bottom: 40px;
                    font-size: 2.2em;
                    font-weight: 700;
                }
                form {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                    gap: 25px 20px;
                    align-items: start;
                }
                label {
                    font-weight: 600;
                    margin-bottom: 8px;
                    display: block;
                    color: #333;
                }
                input, textarea, select {
                    width: 100%;
                    padding: 12px 14px;
                    border: 1px solid #ccc;
                    border-radius: 10px;
                    font-size: 14px;
                    transition: all 0.3s ease;
                    box-sizing: border-box;
                }
                input:focus, textarea:focus, select:focus {
                    border-color: #1a73e8;
                    box-shadow: 0 0 8px rgba(26,115,232,0.2);
                    outline: none;
                }
                textarea {
                    min-height: 60px;
                    resize: vertical;
                }
                button {
                    grid-column: 1 / -1;
                    padding: 16px;
                    background-color: #1a73e8;
                    border: none;
                    color: white;
                    font-size: 16px;
                    font-weight: bold;
                    border-radius: 12px;
                    cursor: pointer;
                    transition: all 0.3s ease;
                    margin-top: 10px;
                }
                button:hover {
                    background-color: #1669c1;
                    transform: translateY(-2px);
                }
                .flash {
                    grid-column: 1 / -1;
                    text-align: center;
                    margin-top: 25px;
                    font-weight: bold;
                    font-size: 1.1em;
                }
                .success { color: green; }
                .danger { color: red; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Daily Sales Entry</h1>
                <form method="POST">
                    {% for header in headers %}
                        <div>
                            <label>{{ header }}</label>
                            {% if header in ["Address", "FBO Name", "Location"] %}
                                <textarea name="{{ header }}" required></textarea>
                            {% else %}
                                <input type="text" name="{{ header }}" required>
                            {% endif %}
                        </div>
                    {% endfor %}
                    <button type="submit">Submit</button>
                </form>
                {% with messages = get_flashed_messages(with_categories=true) %}
                  {% if messages %}
                    <div class="flash">
                    {% for category, message in messages %}
                      <p class="{{ category }}">{{ message }}</p>
                    {% endfor %}
                    </div>
                  {% endif %}
                {% endwith %}
            </div>
        </body>
        </html>
        """

    # ---------------- Flask Routes ----------------
    @app.route('/')
    def home():
        return render_template_string(LOGIN_TEMPLATE)

    @app.route('/login', methods=['POST'])
    def login():
        username = request.form['username']
        password = request.form['password']
        if username == USERNAME and password == PASSWORD:
            return redirect(url_for('sales', name=username))
        else:
            flash("❌ Invalid username or password")
            return redirect(url_for('home'))

    @app.route('/sales/<name>', methods=['GET', 'POST'])
    def sales(name):
        if request.method == "POST":
            values = [request.form.get(h, "") for h in headers]
            try:
                if sheet:
                    sheet.append_row(values)
                    flash("✅ Entry saved successfully!", "success")
                else:
                    flash("⚠️ Google Sheets not connected!", "danger")
            except Exception as e:
                flash(f"❌ Error saving entry: {str(e)}", "danger")
            return redirect(url_for("sales", name=name))
        return render_template_string(SALES_TEMPLATE, headers=headers, name=name)

    # ---------------- Run App ----------------
if __name__ == '__main__':
        app.run(debug=True)

