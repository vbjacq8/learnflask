from flask import Flask, flash, redirect, render_template, request, url_for



app = Flask(__name__)
app.secret_key = 'ff5bb9e2ae3d0512444fc81d05df0f203ffd8f596061f8a7948f4559ad7e5336'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods = ['POST', 'GET'])
def login():
    error = None
    if request.method == 'POST':
        if request.form.get('username') != 'admin' or request.form.get('password') != 'secret':
            error = "Invalid Credentials"
        else:
            flash("Successfully logged in!")
            return redirect(url_for('index'))
        return render_template('login.html', error = error)