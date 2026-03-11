from flask import Flask,render_template,request
from register_voice import register_user
from verify_voice import verify_user

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register",methods=["GET","POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        account = request.form["account"]

        message = register_user(name,account)

        return message

    return render_template("register.html")


@app.route("/login",methods=["GET","POST"])
def login():

    if request.method == "POST":

        account = request.form["account"]

        result = verify_user(account)

        return result

    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)