from flask import Flask
from flask import request

#markupsafe makes sure the strings are HTML safe
from markupsafe import escape

#make an instance of Flask
app = Flask(__name__)

#set the url of the app with the route decorator
@app.route('/user/<username>')
def show_user_profile(username):
    return f'User : {escape(username)}'

#use converters to make sure that the post_id is an int
@app.route('/post/<int:post_id>')
def show_post_id(post_id):
    return f'<h1>Post</h1>\n <p>{post_id}</p>'

#use converter to make sure that subpath is a path
@app.route('/path/<path:subpath>')
def show_subpath(subpath):
    return f'<h1>Subpath</h1>\n <p>{escape(subpath)}</p>'
