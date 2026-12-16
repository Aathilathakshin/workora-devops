
from flask import Flask, jsonify, request
import os


def create_app():
    app = Flask(__name__)

    # In-memory storage
    notes = []
    next_note_id = 1
    visit_count = 0

    # Home page
    @app.get("/")
    def home():
        return """
        <!doctype html>
        <html>
            <head>
                <title>Notes App</title>
            </head>
            <body>
                <h1>Welcome to Notes App</h1>
                <p>A simple Flask notes app.</p>
            </body>
        </html>
        """

    # About page
    @app.get("/about")
    def about():
        return """
        <!doctype html>
        <html>
            <head>
                <title>About</title>
            </head>
            <body>
                <h1>About Workora Notes App</h1>
                <p>A simple Flask application for managing notes.</p>
            </body>
        </html>
        """

    # Health check
    @app.get("/health")
    def health():
        return jsonify({
            "status": "ok",
            "redis": "not configured"
        })

    # Application version
    @app.get("/version")
    def version():
        return jsonify({
            "version": os.getenv("APP_VERSION", "dev")
        })

    # Count visits
    @app.get("/visits")
    def visits():
        nonlocal visit_count
        visit_count += 1

        return jsonify({
            "visits": visit_count,
            "storage": "memory"
        })

    # List all notes
    @app.get("/api/notes")
    def list_notes():
        return jsonify(notes)

    # Create a note
    @app.post("/api/notes")
    def create_note():
        nonlocal next_note_id

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "Invalid JSON"}), 400

        text = data.get("text")

        if not isinstance(text, str):
            return jsonify({"error": "Note text is required"}), 400

        text = text.strip()

        if not text or len(text) > 200:
            return jsonify({"error": "Note must contain 1 to 200 characters"}), 400

        note = {
            "id": next_note_id,
            "text": text
        }

        notes.append(note)
        next_note_id += 1

        return jsonify(note), 201

    # Get a single note
    @app.get("/api/notes/<int:note_id>")
    def get_note(note_id):
        for note in notes:
            if note["id"] == note_id:
                return jsonify(note)

        return jsonify({"error": "Note not found"}), 404

    # Delete a note
    @app.delete("/api/notes/<int:note_id>")
    def delete_note(note_id):
        for note in notes:
            if note["id"] == note_id:
                notes.remove(note)
                return "", 204

        return jsonify({"error": "Note not found"}), 404

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="127.0.0.1", port=8000, debug=True)
