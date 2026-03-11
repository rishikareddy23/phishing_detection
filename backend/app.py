from flask import Flask, request, jsonify
from flask_cors import CORS
from utils.predictor import predict_url
import os
import traceback

app = Flask(__name__)
CORS(app)

# ---------------- Upload Folder Setup ----------------
UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ---------------- API Routes ----------------

@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "message": "URLBERT API is running"})


@app.route("/api/predict", methods=["POST"])
def predict():
    """Predict whether a URL is safe or phishing."""
    data = request.get_json()

    if not data or "url" not in data:
        return jsonify({"error": "Missing 'url' field in request body"}), 400

    url = data["url"].strip()
    if not url:
        return jsonify({"error": "URL cannot be empty"}), 400

    try:
        result, confidence = predict_url(url)

        # Normalize result to lowercase for frontend
        status = "phishing" if result == "UNSAFE" else "safe"

        return jsonify({
            "status": status,
            "confidence": round(confidence * 100, 2),
            "url": url
        })

    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": f"Prediction failed: {str(e)}"}), 500


@app.route("/api/predict-screenshot", methods=["POST"])
def predict_screenshot():
    """Accept an image upload, extract URLs via OCR, and predict."""
    if "screenshot" not in request.files:
        return jsonify({"error": "No screenshot file provided"}), 400

    file = request.files["screenshot"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    try:
        # Save uploaded file
        save_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(save_path)

        # OCR → extract URL → predict
        from utils.ocr_utils import extract_and_analyze_url
        ocr_result = extract_and_analyze_url(save_path)

        # Clean up uploaded file
        try:
            os.remove(save_path)
        except OSError:
            pass

        # If OCR returned an error string (no URL found)
        if isinstance(ocr_result, str):
            return jsonify({"error": ocr_result}), 400

        # OCR returns (result, confidence) tuple
        result, confidence = ocr_result
        status = "phishing" if result == "UNSAFE" else "safe"

        return jsonify({
            "status": status,
            "confidence": round(confidence * 100, 2),
            "url": "Extracted from screenshot"
        })

    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": f"Screenshot analysis failed: {str(e)}"}), 500


# ---------------- Run App ----------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)