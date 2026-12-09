from flask import Flask, jsonify, request
from soap_client import get_location_details

app = Flask(__name__)


# GET: URL/location/29172
@app.route("/location/<zip_code>", methods=["GET"])
def location_get(zip_code):
    try:
        result = get_location_details(zip_code)
        return jsonify(result)

    except Exception as exc:
        return jsonify({"error": f"-- INVALID -- {exc}"}), 400


# POST: ZIP in JSON ex: {"zip": "29172"}
@app.route("/location", methods=["POST"])
def location_post():
    data = request.get_json(silent=True) or {}
    zip_code = str(data.get("zip", "")).strip()
    try:
        result = get_location_details(zip_code)
        return jsonify(result)
    except Exception as exc:
        return jsonify({"error": f"-- INVALID -- {exc}"}), 400


if __name__ == "__main__":
    app.run(debug=True)
