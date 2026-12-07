import os
from flask import Flask, request, jsonify
from jobfeed.feed import load, search

app = Flask(__name__)
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "jobs.json")
JOBS = load(DATA)

@app.get("/jobs")
def jobs():
    city = request.args.get("city") or None
    q = request.args.get("q") or None
    fresher_only = request.args.get("fresher_only", "true").lower() != "false"
    return jsonify(search(JOBS, city=city, role_contains=q, fresher_only=fresher_only))

if __name__ == "__main__":
    app.run(debug=True)
