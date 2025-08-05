from flask import Flask, render_template
import requests

app = Flask(__name__)

QUOTE_API = "https://zenquotes.io/api/random"

def get_quote():
    """Fetch one quote as (text, author). Fallback to static quote on error."""
    try:
        resp = requests.get(QUOTE_API, timeout=4)
        resp.raise_for_status()
        data = resp.json()[0]
        return data["q"], data["a"]
    except Exception:
        return "Believe you can and you're halfway there.", "Theodore Roosevelt"

@app.route("/")
def index():
    quote, author = get_quote()
    return render_template("index.html", quote=quote, author=author)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
