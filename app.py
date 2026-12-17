from flask import Flask, render_template, request

app = Flask(__name__)

# TODO: Add a route for the index template:
@app.route("/")
def index():
    name = request.args.get("name", "world!")
    return render_template("index.html", name=name)

# TODO: Add a route for Ms. Paulino's template:
@app.route("/mspaulino")
def mspaulino():
    Pname = request.args.get("mspaulino", "world!")
    return render_template("mspaulino.html", name=Pname)

@app.route("/brian")
def brian():
    Bname = request.args.get("brian", "world!")
    return render_template("brian.html", name=Bname)