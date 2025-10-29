from flask import Flask, render_template_string, request, redirect, url_for, flash
import gspread
from google.oauth2.service_account import Credentials
import os
import json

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

# ---------------- Dummy Login Credentials ----------------
USERNAME = 'Aruna'
PASSWORD = 'Aruna@229'

# ---------------- FBO Data Mapping ----------------
fbo_data = {
    "Adayarithis Restaurants": {"Location": "Nungambakkam", "District": "Chennai", "Zone": "1"},
    "Another FBO": {"Location": "T Nagar", "District": "Chennai", "Zone": "2"}
}

# ---------------- Dropdown Defaults ----------------
vehicle_options = ["Truck 1", "Truck 2", "Van 1"]
executive_options = ["John", "Priya", "Arun"]

# ---------------- Login Template ----------------
LOGIN_TEMPLATE = r"""
<!DOCTYPE html>
<html>
<head>
    <title>Login</title>
    <style>
        body { font-family: Arial, sans-serif; display:flex; justify-content:center; align-items:center; min-height:100vh; background:#f7f9fb;}
        .login-box { background:white; padding:40px; border-radius:15px; box-shadow:0 8px 20px rgba(0,0,0,0.1);}
        h2 { text-align:center; color:#2b6cb0; }
        input, button { width:100%; padding:12px; margin-top:10px; border-radius:8px; border:1px solid #ccc; font-size:15px;}
        button { background:#2b6cb0; color:white; border:none; cursor:pointer; }
        button:hover { background:#224c8a; }
        .flash { color:red; font-weight:bold; text-align:center; margin-top:15px;}
    </style>
</head>
<body>
<div class="login-box">
    <h2>Login</h2>
    <form method="POST" action="/login">
        <input type="text" name="username" placeholder="Username" required>
        <input type="password" name="password" placeholder="Password" required>
        <button type="submit">Sign In</button>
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

# ---------------- Sales Template ----------------
SALES_TEMPLATE = r"""
<!DOCTYPE html>
<html>
<head>
    <title>Daily Sales Entry</title>
    <style>
        body { margin:0; font-family: Arial, sans-serif; background:#f4f6f9; display:flex; min-height:100vh; }
        .sidebar {
            width: 250px; background: #2b6cb0; color: white; padding: 25px;
            display: flex; flex-direction: column; align-items: center;
        }
        .sidebar h2 { margin-bottom: 30px; }
        .sidebar a {
            color: white; text-decoration: none; display: block;
            padding: 10px 15px; width: 100%; text-align: center;
            border-radius: 8px; margin-bottom: 10px;
        }
        .sidebar a:hover { background: rgba(255,255,255,0.2); }

        .main {
            flex-grow: 1; padding: 40px; display: flex; justify-content: center; align-items: flex-start;
        }
        .form-container {
            background: white; padding: 40px; border-radius: 15px;
            width: 100%; max-width: 1100px; box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        h2 { text-align: center; color: #2b6cb0; margin-bottom: 30px; }

        form { display:grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap:20px; }
        label { font-weight:bold; color:#333; }
        input, select, textarea { width:100%; padding:10px; border-radius:8px; border:1px solid #ccc; font-size:14px; }
        input[readonly] { background:#f3f3f3; }
        button {
            grid-column:1/-1; padding:15px; background:#2b6cb0; color:white;
            border:none; border-radius:10px; cursor:pointer; font-size:16px;
        }
        button:hover { background:#224c8a; }
        .flash { grid-column:1/-1; text-align:center; font-weight:bold; margin-top:10px; color:green;}
    </style>
</head>
<body>
    <div class="sidebar">
        <h2>Menu</h2>
        <a href="#">🏠 Dashboard</a>
        <a href="#">📝 New Entry</a>
        <a href="#">📊 Reports</a>
        <a href="/">🚪 Logout</a>
    </div>

    <div class="main">
        <div class="form-container">
            <h2>Daily Sales Entry</h2>
            <form method="POST">
                <div><label>FBO Name *</label>
                    <select name="FBO Name" id="fbo_name" onchange="updateFields()" required>
                        <option value="">--Select--</option>
                        {% for fbo in fbo_data %}
                            <option value="{{ fbo }}">{{ fbo }}</option>
                        {% endfor %}
                    </select>
                </div>
                <div><label>Location *</label><input type="text" id="location" name="Location" required readonly></div>
                <div><label>District *</label><input type="text" id="district" name="District" readonly></div>
                <div><label>Zone *</label><input type="text" id="zone" name="Zone" readonly></div>
                <div><label>Month *</label><input type="text" name="Month"  required></div>
                <div><label>Date *</label><input type="date" name="Date" required></div>
                <div><label>Bill No *</label><input type="text" name="Bill No" required></div>
                <div><label>Type *</label>
                    <select name="Type" required>
                        <option value="">--Select--</option><option>NC</option><option>EC</option><option>HVC</option>
                    </select>
                </div>
                <div><label>FOC *</label>
                    <select name="FOC" required>
                        <option value="">--Select--</option>
                        <option>3</option><option>5</option><option>7</option><option>10</option><option>15</option><option>20</option><option>30</option><option>45</option><option>60</option>
                    </select>
                </div>
                <div><label>Qty Kg *</label><input type="number" id="qty" name="Qty Kg" required></div>
                <div><label>Cost/Kg *</label><input type="number" id="cost" name="Cost/Kg" required></div>
                <div><label>Total Amount</label><input type="number" id="total" name="Total Amount" readonly></div>
                <div><label>Vehicle *</label>
                    <select name="Vehicle" id="vehicle" required>
                        {% for v in vehicle_options %}<option value="{{v}}">{{v}}</option>{% endfor %}
                    </select>
                </div>
                <div><label>Executive *</label>
                    <select name="Executive" id="executive" required>
                        {% for e in executive_options %}<option value="{{e}}">{{e}}</option>{% endfor %}
                    </select>
                </div>
                <div><label>Paid/Np *</label>
                    <select name="Paid/Np" required>
                        <option value="">--Select--</option><option>Paid</option><option>Not Paid</option><option>NEFT</option>
                    </select>
                </div>
                <div><label>Enrollment By *</label><input type="text" name="Enrollment By" required></div>
                <div><label>Phone No *</label><input type="text" name="Phone No" pattern="\d{10}" required></div>
                <div style="grid-column:1/-1;"><label>Address *</label><textarea name="Address" required></textarea></div>

                <button type="submit">Submit Entry</button>
                {% with messages = get_flashed_messages(with_categories=true) %}
                  {% if messages %}
                    <div class="flash">
                    {% for category, message in messages %}
                      <p>{{ message }}</p>
                    {% endfor %}
                    </div>
                  {% endif %}
                {% endwith %}
            </form>
        </div>
    </div>

    <script>
        const fboData = {{ fbo_data | tojson }};
        const fboSelect = document.getElementById('fbo_name');
        const locationField = document.getElementById('location');
        const districtField = document.getElementById('district');
        const zoneField = document.getElementById('zone');
        const qty = document.getElementById('qty');
        const cost = document.getElementById('cost');
        const total = document.getElementById('total');

        function updateFields() {
            const fboName = fboSelect.value;
            if (fboData[fboName]) {
                locationField.value = fboData[fboName].Location;
                districtField.value = fboData[fboName].District;
                zoneField.value = fboData[fboName].Zone;
            } else {
                locationField.value = '';
                districtField.value = '';
                zoneField.value = '';
            }
        }

        qty.addEventListener('input', () => total.value = (qty.value||0)*(cost.value||0));
        cost.addEventListener('input', () => total.value = (qty.value||0)*(cost.value||0));
    </script>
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
        values = request.form.to_dict()
        try:
            qty = float(values.get("Qty Kg",0))
            cost = float(values.get("Cost/Kg",0))
            values["Total Amount"] = qty * cost

            if sheet:
                headers = [
                    "FBO Name", "Location", "District", "Zone", "Month", "Date", "Bill No", "Type", "FOC",
                    "Qty Kg", "Cost/Kg", "Total Amount", "Vehicle", "Executive",
                    "Paid/Np", "Enrollment By", "Phone No", "Address"
                ]
                row = [values.get(h,"") for h in headers]
                sheet.append_row(row)
                flash("✅ Entry saved successfully!","success")
            else:
                flash("⚠️ Google Sheets not connected!","danger")

        except Exception as e:
            flash(f"❌ Error saving entry: {str(e)}","danger")

        return redirect(url_for("sales",name=name))

    return render_template_string(SALES_TEMPLATE,
                                  name=name,
                                  fbo_data=fbo_data,
                                  vehicle_options=vehicle_options,
                                  executive_options=executive_options)

if __name__ == '__main__':
    app.run(debug=True)
