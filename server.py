from flask import Flask, render_template, request
from crawler import run_crawler

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    tp = request.form["tp"]
    addr = request.form["addr"]
    sido = request.form["sido"]
    sigungu = request.form["sigungu"]
    road = request.form["road"]
    bldg = request.form["bldg"]

    result = run_crawler(tp, addr, sido, sigungu, road, bldg)
    return render_template("result.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
