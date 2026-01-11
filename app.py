from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    """Render the homepage."""
    return render_template("index.html")

if __name__ == "__main__":
    # Run in debug mode for development
    app.run(debug=True)
