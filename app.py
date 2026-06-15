from flask import Flask, request, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    name = request.form.get("name", "").strip()
    bio = request.form.get("bio", "").strip()
    image_url = request.form.get("image_url", "").strip()

    if not name:
        return jsonify({"error": "Name is required"}), 400

    profile_data = {
        "name": name,
        "bio": bio,
        "image_url": image_url
    }

    return jsonify(profile_data)

if __name__ == "__main__":
    app.run(debug=True)
