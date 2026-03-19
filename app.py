from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

@app.route('/save-result', methods=['POST'])
def save():
    data = request.json
    try:
        with open("leaderboard.json", "r+") as f:
            records = json.load(f)
            records.append(data)
            f.seek(0)
            json.dump(records, f, indent=4)
    except:
        with open("leaderboard.json", "w") as f:
            json.dump([data], f, indent=4)
    return jsonify({"msg": "Success"})

if __name__ == "__main__":
    app.run(port=5000)