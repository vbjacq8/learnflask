from flask import Flask
from flask import request

#markupsafe makes sure the strings are HTML safe
from markupsafe import escape

#make an instance of Flask
app = Flask(__name__)

#set the url of the app with the route decorator
@app.route('/hello/name')
def hello():
    name = request.args.get("name", "Joe")
    return f"Hello, {escape(name)} !"

@app.route('/')
def hello_world():
    return " <h2> Test</h3>\n <p> Hello, World!</p>"
