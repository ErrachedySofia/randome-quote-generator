
from flask import Flask, jsonify, render_template
import requests

app = Flask(
    __name__,
    template_folder="../frontend"
)

API_URL = "https://dummyjson.com/quotes/random"


@app.route("/")
def home():
    return render_template("index.html")


def get_random_quote():
    try:
        response = requests.get(API_URL, timeout=10)

        if response.status_code == 200:
            data = response.json()

            quote = data.get("quote")
            author = data.get("author")

            return {
                "quote": quote,
                "author": author
            }

        else:
            return {"error": "Failed to fetch quote from API."}

    except requests.exceptions.RequestException as e:
        return {"error": str(e)}


@app.route("/api/quote")
def api_quote():
    result = get_random_quote()
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
