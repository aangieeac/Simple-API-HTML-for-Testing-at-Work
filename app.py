from flask import Flask, request, render_template

app = Flask(__name__)
API_KEY = "mysecretkey123"

@app.route("/login", methods=["GET"])
def login():
    return render_template("login.html")

@app.route("/hello", methods=["POST"])
def hello():
    key = request.form.get("key")
    if key != API_KEY:
        return "Invalid API key", 403
    name = request.form.get("name", "World")
    return f"Hello {name}!"

# Only run locally
if __name__ == "__main__":
    app.run()