from flask import Flask, redirect, abort, url_for, render_template, make_response


app = Flask(__name__)


@app.route('/')
def index():
    return redirect(url_for('login'))



@app.route('/login/')
def login():
    return abort(401)

@app.errorhandler(401)
def error(error):
    return render_template('test.html'), 401

@app.errorhandler(404)
def not_found(error):
    resp = make_response(render_template('login.html', error = error))
    resp.headers['Something'] = 'A value'
    return resp

