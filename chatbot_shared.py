import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Blueprint, jsonify, request, session
from google import genai

IAS_DIR = Path(__file__).resolve().parent
CHATBOT_DIR = IAS_DIR / "shared_folder" / "syllabus" / "chatbot"

load_dotenv(IAS_DIR / ".env")


def create_chatbot(module, login_key, audience):
    bp = Blueprint(
        "chatbot", __name__,
        static_folder=str(CHATBOT_DIR),
        static_url_path=f"/{module}/chatbot-files",
        template_folder=str(CHATBOT_DIR),
    )

    @bp.route(f"/{module}/chatbot", methods=["POST"])
    def chat():
        if not session.get(login_key):
            return jsonify(reply="Please login first!"), 401

        message = (request.get_json(silent=True) or {}).get("message", "").strip()
        if not message:
            return jsonify(reply="Kuch to likhiye 🙂"), 400

        try:
            client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=message,
                config={"system_instruction":
                        f"You are IASI, an assistant for {audience} of a student internship portal. "
                        "Always reply in the same language and script as the user's "
                        "latest message. For example, Hinglish gets Hinglish, Marathi "
                        "gets Marathi, English gets English. If the language is unclear, "
                        "reply in English. Keep answers short, in plain text."}
            )
            return jsonify(reply=response.text)
        except Exception as e:
            print("Gemini error:", e)
            return jsonify(reply="Sorry, I can't answer right now. Please try again later."), 500

    return bp