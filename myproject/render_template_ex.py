from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route('/hello/')
@app.route('/hello/<name>')
def hello(name = None):
    return render_template('render_template_ex.html', person=name)

@app.route('/test/')
def test():
    return render_template('render_template_ex.css')

    