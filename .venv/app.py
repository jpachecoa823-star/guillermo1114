from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Aplicacion flask para IOT</h1>"
