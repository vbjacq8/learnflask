from flask import Flask, session, render_template, request, redirect, url_for


app = Flask(__name__)

app.secret_key = 'ff5bb9e2ae3d0512444fc81d05df0f203ffd8f596061f8a7948f4559ad7e5336/'

@app.route('/')
def index():
    if "username" in session:
        return f"logged in as {session['username']}!"
    else:
        return "You are not logged in"

@app.route('/login', methods = ['GET', 'POST'])
def login():
    if request.method == 'POST':
        session['username'] = request.form.get('username')
        return redirect(url_for('index'))
    else:
        return '''
        <form action="http://localhost:5000/login" method="post">
            <p><input type=text name=username>
            <p><input type=submit value=Login>
        </form>
        '''

@app.route('/logout')
def logout():
    session.pop('username', None)
    redirect(url_for('index'))
