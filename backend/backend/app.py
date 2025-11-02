from flask import Flask, jsonify
import requests

app = Flask(__name__)

GITHUB_USER = "SudaisJ"

@app.route("/stats")
def github_stats():
    url = f"https://api.github.com/users/{GITHUB_USER}"  # ✅ correct endpoint
    res = requests.get(url)
    if res.status_code != 200:
        return jsonify({"error": "GitHub API error", "status_code": res.status_code}), 500

    data = res.json()
    result = {
        "name": data.get("name"),
        "public_repos": data.get("public_repos"),
        "followers": data.get("followers"),
        "following": data.get("following"),
    }
    return jsonify(result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
