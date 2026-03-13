from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route("/")
def mainRuta():
    return "<marquee>Puro pinche TEC</marquee>";

@app.route("/saludo")
def saludo():
    return "<center><H1>Cabrones se van a morir</H1>";

@app.route('/hello/')
@app.route('/hello/<name>')
def hello(name=None):
        return render_template('hello.html', person=name)
