"""
Hymn Explorer - Flask Backend
Run with: python server.py
Then open: http://localhost:5000
"""

from flask import Flask, jsonify, request, send_from_directory
import json
import os

app = Flask(__name__, static_folder="static", template_folder="static")

DATA_FILE = os.path.join(os.path.dirname(__file__), "data", "hymns.json")


def load_hymns():
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["hymns"]


def normalise(hymn):
    """
    Normalise a raw hymn record into a consistent shape for the frontend:
      - verses: array-of-arrays  ->  flat string (lines joined, verses separated by blank line)
      - chorus / addedChorus: string or array  ->  flat string
      - tunelink: array  ->  single URL string (or None)
    """
    def lines_to_str(val):
        if not val:
            return ""
        if isinstance(val, list):
            if val and isinstance(val[0], list):
                return "\n\n".join("\n".join(line for line in verse) for verse in val)
            return "\n".join(val)
        return str(val)

    tunelink  = hymn.get("tunelink")
    audio_url = tunelink[0] if isinstance(tunelink, list) and tunelink else None

    return {
        "id":          hymn["id"],
        "title":       hymn.get("title", ""),
        "language":    hymn.get("language", ""),
        "group":       hymn.get("group", ""),
        "verses":      lines_to_str(hymn.get("verses", [])),
        "chorus":      lines_to_str(hymn.get("chorus", "")),
        "addedChorus": lines_to_str(hymn.get("addedChorus", "")),
        "audio_url":   audio_url,
        "has_audio":   bool(audio_url),
    }


# ── Serve the frontend ─────────────────────────────────────────────────────────

@app.route("/")
def index():
    return send_from_directory("static", "index.html")


# ── API Endpoints ──────────────────────────────────────────────────────────────

@app.route("/api/hymns", methods=["GET"])
def get_hymns():
    """
    Returns hymns, optionally filtered by:
      ?q=<search term>       - searches title and verse text
      ?group=<group name>    - filters by hymn group
      ?language=<language>   - filters by language (english / yoruba)
      ?id=<hymn number>      - returns both language versions of a hymn
    """
    hymns = [normalise(h) for h in load_hymns()]

    query    = request.args.get("q",        "").strip().lower()
    group    = request.args.get("group",    "").strip()
    language = request.args.get("language", "").strip().lower()
    hymn_id  = request.args.get("id",       "").strip()

    if query:
        hymns = [
            h for h in hymns
            if query in h["title"].lower() or query in h["verses"].lower()
        ]
    if group:
        hymns = [h for h in hymns if h["group"] == group]
    if language:
        hymns = [h for h in hymns if h["language"].lower() == language]
    if hymn_id:
        hymns = [h for h in hymns if str(h["id"]) == hymn_id]

    return jsonify(hymns)


@app.route("/api/hymns/<int:hymn_id>", methods=["GET"])
def get_hymn(hymn_id):
    """Returns both language versions of a hymn by its number."""
    hymns = [normalise(h) for h in load_hymns()]
    results = [h for h in hymns if h["id"] == hymn_id]
    if not results:
        return jsonify({"error": "Hymn not found"}), 404
    return jsonify(results)


@app.route("/api/groups", methods=["GET"])
def get_groups():
    """Returns unique hymn groups. Optional ?language= filter."""
    hymns = load_hymns()
    language = request.args.get("language", "").strip().lower()
    if language:
        hymns = [h for h in hymns if h.get("language", "").lower() == language]
    groups = sorted(set(h["group"] for h in hymns if h.get("group")))
    return jsonify(groups)


@app.route("/api/languages", methods=["GET"])
def get_languages():
    """Returns all unique languages."""
    hymns = load_hymns()
    languages = sorted(set(h["language"] for h in hymns if h.get("language")))
    return jsonify(languages)


@app.route("/api/stats", methods=["GET"])
def get_stats():
    """Returns summary statistics."""
    hymns = load_hymns()
    total_unique = len(set(h["id"] for h in hymns))
    by_language  = {}
    for h in hymns:
        lang = h.get("language", "unknown")
        by_language[lang] = by_language.get(lang, 0) + 1
    return jsonify({
        "total_hymns":   total_unique,
        "total_records": len(hymns),
        "by_language":   by_language,
        "total_groups":  len(set(h["group"] for h in hymns if h.get("group"))),
    })


# ── Run ────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("\n Hymn Explorer running at http://localhost:5000\n")
    app.run(debug=True, port=5000)
