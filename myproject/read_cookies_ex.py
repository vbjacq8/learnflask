from flask import Flask, request


app = Flask(__name__)


@app.route('/')
def index():
    #use request.cookies.get() instead of request.cookies[] because the latter causes a keyError.
    username = request.cookies.get('username')

from flask import make_response


