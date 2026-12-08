# Hello World application in Flask

from flask import Flask
app = Flask(__name__)

calls = 0

@app.route('/')
def hello_world():
    return 'Hello, World! {} calls'.format(calls)
