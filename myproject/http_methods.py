from flask import Flask
from markupsafe import escape
from flask import request

app = Flask(__name__)

'''
@app.route('/login/<username>', methods = ['GET', 'POST'])
def login(username):
    if request.method == 'POST':
        return '<p>You are logged in!</p>'
    else:
        return '<p>Log in here: </p>'
'''


#OR we can get rid of that logic and just alter the decorators. 


@app.get('/login')
def login_get():
    return '<h2>Log in here: </h2>'

@app.post('/login/<username>')
def login_post(username):
    return f'<h2>Hey {username}! </h2>'

