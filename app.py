from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def hello():
    return render_template_string("<h1>Hello, world! 👋</h1>")

if __name__ == "__main__":
    # Use debug=True for development only
    app.run(host="0.0.0.0", port=5000, debug=True)
