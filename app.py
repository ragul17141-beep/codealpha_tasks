from flask import Flask, render_template, request, jsonify
from deep_translator import MyMemoryTranslator

app = Flask(__name__)

LANGUAGES = {
    "en": "en-GB",
    "ta": "ta-IN",
    "hi": "hi-IN",
    "fr": "fr-FR",
    "es": "es-ES",
    "de": "de-DE",
    "ja": "ja-JP",
    "zh-CN": "zh-CN",
    "ar": "ar-SA"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate():
    try:
        data = request.get_json()

        text = data.get("text", "").strip()
        source = data.get("source", "en")
        target = data.get("target", "ta")

        if not text:
            return jsonify({"error": "Please enter text"}), 400

        source_code = LANGUAGES.get(source)
        target_code = LANGUAGES.get(target)

        if not source_code or not target_code:
            return jsonify({"error": "Unsupported language"}), 400

        translator = MyMemoryTranslator(
            source=source_code,
            target=target_code
        )

        result = translator.translate(text)

        return jsonify({"translated": result})

    except Exception as e:
        print("Translation error:", str(e))
        return jsonify({
            "error": "Translation service unavailable. Please try again later."
        }), 503

if __name__ == "__main__":
    app.run(debug=True)
