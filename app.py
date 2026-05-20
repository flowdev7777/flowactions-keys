from flask import Flask, request, jsonify

app = Flask(__name__)

def get_keys():
    try:
        with open("keys.txt", "r") as f:
            keys = [line.strip() for line in f.readlines() if line.strip()]
        return keys
    except:
        return []

@app.route("/check", methods=["GET"])
def check_key():
    key = request.args.get("key", "")
    if not key:
        return jsonify({"valid": False, "message": "Kein Key angegeben"})
    
    keys = get_keys()
    if key in keys:
        return jsonify({"valid": True, "message": "Key gueltig"})
    else:
        return jsonify({"valid": False, "message": "Key ungueltig"})

@app.route("/", methods=["GET"])
def index():
    return "Flow Actions Key Server läuft!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
