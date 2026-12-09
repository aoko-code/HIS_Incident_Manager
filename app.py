from flask import Flask

app = Flask(__name__)

#homepage
@app.route("/")
def home():
    return "<h1>HIS Incident Manager</h1> <p>Welcome to our Page</p>"

if __name__ == "__main__":
    app.run(debug=True)