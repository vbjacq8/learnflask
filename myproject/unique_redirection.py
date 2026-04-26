from flask import Flask

app = Flask(__name__)

#canonical route has a trailing slash but entering it without the trailing slash is fine
@app.route('/projects/')
def display_projects():
    return f'<h1>Here are some projects</h1>'


#canonical route does not have a trailing slash, entering it WITH it is not fine. 
@app.route('/about')
def display_about():
    return f'<h1>About us:</h1>\n <p>blablablablabla</p>'