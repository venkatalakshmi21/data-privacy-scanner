from flask import Flask, render_template, request, jsonify
from Scanner import scan_text
 
app = Flask(__name__)
 
@app.route("/")
def index():
    return render_template("index.html")
 
@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()
    text = data.get("text", "").strip()
 
    if not text:
        return jsonify({"error": "No text provided"}), 400
 
    if len(text) < 50:
        return jsonify({"error": "Text is too short. Please paste a full privacy policy or longer text."}), 400
 
    result = scan_text(text)
    return jsonify(result)
 
if __name__ == "__main__":
    app.run(debug=True)
    