from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dummy credentials (replace with DB check later)
USERNAME = 'admin'
PASSWORD = 'password123'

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
    return render_template('Zone.py', name=name)

if __name__ == '__main__':
    app.run(debug=True)
