from flask import Flask
from markupsafe import escape
from flask import request
from flask import render_template

app = Flask(__name__)

db : dict[str, str] = {'John' : 'joemama'}

@app.route('/')
def login_prompt():
    return render_template('test.html')

@app.route('/login', methods = ['POST', 'GET'])
def login():
    error = None
    if request.method == 'POST':
        if valid_login(escape(request.form.get('username')), escape(request.form.get('password'))):
            return log_the_user_in(escape(request.form.get('username')))
        else: 
            error = "Invalid username/password"
            return render_template('login.html', error = error)
    else: return "<h1>Send a request (POST method) pls </h1>"

def valid_login(usr: str, password: str)->bool:
    if db.get(usr) == password:
        return True
    return False

def log_the_user_in(usr: str):
    return render_template('userpage.html', name = usr)