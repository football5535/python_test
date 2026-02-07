from flask import Flask, redirect, render_template, request
import os
import json

import werkzeug

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), 'templates'))

@app.route('/')
def home(a=None):
    return render_template('home.html', title="Home", a=a)

@app.route('/logged_in')
def render_logged_in():
    with open("data.json", "r") as f:
        data = json.load(f)
        username = data.get("username", "")
    return render_template('logged_in.html', username=username, title="Logged In")

@app.route('/login_page')
def login_page():
    return render_template('index.html' , title="Login")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
    else:
        username = request.args.get("username")
        password = request.args.get("password")

    with open("data.json", "r") as f:
        data = json.load(f)
        username_in_file = data.get("username")
        password_in_file = data.get("password")

    if username_in_file is None and password_in_file is None:
        password = werkzeug.security.generate_password_hash(password)
        data = {"username": username, "password": password}
        with open("data.json", "w") as f:
            json.dump(data, f)
        return redirect('/logged_in')
    elif username == username_in_file and werkzeug.security.check_password_hash(password_in_file, password):
        return redirect('/logged_in')
    else:
        return redirect('/login_page')

@app.route("/logout")
def logout():
    with open("data.json", "w") as f:
        json.dump({}, f)
    return redirect('/login_page')



if __name__ == '__main__':
    app.run(debug=True)

