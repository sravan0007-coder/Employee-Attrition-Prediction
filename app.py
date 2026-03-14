from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    age = int(request.form["age"])
    income = int(request.form["income"])
    years = int(request.form["years"])
    satisfaction = int(request.form["satisfaction"])

    # Simple logic for demo prediction
    if satisfaction <= 2 or years <= 2 or income < 4000:
        result = "Employee may leave the company"
    else:
        result = "Employee will stay in the company"

    return render_template("index.html", prediction_text=result)

if __name__ == "__main__":
    app.run(debug=True)