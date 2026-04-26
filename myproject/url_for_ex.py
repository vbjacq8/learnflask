from flask import Flask
from flask import url_for

app = Flask(__name__)

@app.route('/')
def index():
    return 'index'

@app.route('/login')
def login():
    return 'login page'

@app.route('/user/<string:username>')
def profile(username):
    return f'<h1>{username}\'s profile</h1>'


#print the urls to the command line
with app.test_request_context():
    print(url_for('index'))
    print(url_for('login', next = '/'))
    print(url_for('profile', username = 'Vohn Jacquez'))
    print('\n')


