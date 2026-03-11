from flask import Flask,jsonify

app=Flask(__name__)

logs=[]

@app.route("/")
def home():

    return jsonify(logs)

def add_log(entry):

    logs.append(entry)

def run_dashboard():

    app.run(host="0.0.0.0",port=5000)