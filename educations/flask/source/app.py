from flask import Flask, render_template, url_for
import random

app = Flask(__name__)
# app = Flask(__name__, template_folder="temp")

def welcome():
    return "<h1 style='color: red'>Welcome!</h1>"

@app.route("/")
def welcome():
    # return render_template("index.html")
    number = random.randint(1, 5)
    return render_template("index.html", random_number=number)

@app.route("/user/<string:name>")
def user(name):
    user = name
    return f"<h1>Welcome <span style='color: red'>{user}<span></h1>"

@app.route("/blog/<path:name>") # for Example: http://127.0.0.1:5000/blog/flask
def path(name):
    return render_template("index.html")

@app.route("/list")
def home():
    number_list = [1, 2, 3, 4, 5, 6, 1.5]
    return render_template("index.html", number_list=number_list)

if __name__ == "__main__":
    app.run(debug=True)