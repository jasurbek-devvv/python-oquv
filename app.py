from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def bosh_sahifa():
    return render_template("bosh.html")

@app.route("/haqida")
def haqida():
    return "Men Jasurbekman, axborot xavfsizligni o'rganyapman."

@app.route("/forma", methods=["GET", "POST"])
def forma():
    ism = None
    if request.method == "POST":
        ism = request.form["ism"]
    return render_template("forma.html", ism=ism)

app.run(debug=True)