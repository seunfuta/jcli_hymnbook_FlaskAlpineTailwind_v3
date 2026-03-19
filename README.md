# 🎵 Hymn Explorer

A beautiful, searchable hymn library built with Flask + Alpine.js + Tailwind CSS.

---

## Project Structure

```
hymn-explorer/
├── server.py              ← Flask backend (API endpoints)
├── data/
│   └── hymns.json         ← Your hymn data
├── static/
│   └── index.html         ← Frontend (Alpine.js + Tailwind)
├── audio/                 ← Drop your .mp3 files here
│   └── (your audio files)
└── README.md
```

---

## Setup

### 1. Install Flask (one-time)
```bash
pip install flask
```

### 2. Add your audio files
Drop `.mp3` files into the `audio/` folder.
The filename must match the `audio_file` field in `hymns.json`.

### 3. Run the server
```bash
python server.py
```

### 4. Open the app
Visit: [http://localhost:5000](http://localhost:5000)

---

## Adding Hymns

Edit `data/hymns.json`. Each hymn follows this structure:

```json
{
  "id": 11,
  "title": "Your Hymn Title",
  "group": "Group Name",
  "language": "English",
  "lyrics": "First line of hymn\nSecond line\n\nSecond verse here",
  "translation": "Notes about the hymn's origin and translation history.",
  "has_audio": true,
  "audio_file": "your_audio_file.mp3"
}
```

**Tips:**
- Use `\n` for line breaks within lyrics
- Set `"has_audio": false` and `"audio_file": null` if no recording exists
- `id` must be unique for each hymn

---

## API Endpoints

| Endpoint | Description |
|---|---|
| `GET /api/hymns` | All hymns |
| `GET /api/hymns?q=grace` | Search by title or lyrics |
| `GET /api/hymns?group=Celtic Hymns` | Filter by group |
| `GET /api/hymns?language=Latin` | Filter by language |
| `GET /api/hymns?q=grace&language=English` | Combined filters |
| `GET /api/hymns/<id>` | Single hymn by ID |
| `GET /api/groups` | All unique groups |
| `GET /api/languages` | All unique languages |

---

## Tech Stack

| Layer | Technology | Why |
|---|---|---|
| Backend | Flask (Python) | Simple, Pythonic, minimal setup |
| Frontend reactivity | Alpine.js (CDN) | Lightweight, no build step |
| Styling | Tailwind CSS (CDN) | Utility-first, beautiful results |
| Fonts | Google Fonts | Cormorant Garamond + Crimson Pro |
| Data | JSON file | Easy to edit, no database needed |
