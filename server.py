"""IELTS Academic Practice Studio HTTP Server & SQLite Progress Store."""

import json
import mimetypes
import sqlite3
import threading
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from prompts_bank import (
    SPEAKING_TOPICS,
    GRAMMAR_DRILLS,
    WRITING_PROMPTS,
    READING_PASSAGES,
    LISTENING_SCRIPTS,
)
from grammar_lessons import GRAMMAR_LESSONS
from grammar_guide import GRAMMAR_GUIDE
from themed_lessons import THEMED_LESSONS
from ollama_client import (
    list_models,
    examiner_reply_and_followup,
    evaluate_speaking_session,
    evaluate_writing_submission,
    generate_ai_grammar_drill,
    generate_ai_speaking_topic,
    generate_ai_writing_prompt,
    generate_ai_reading_passage,
    generate_ai_listening_dialogue,
)

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
DB_PATH = BASE_DIR / "ielts_progress.db"
DB_LOCK = threading.Lock()


def init_db():
    with DB_LOCK:
        conn = sqlite3.connect(DB_PATH)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                module TEXT NOT NULL,
                topic TEXT NOT NULL,
                score REAL,
                max_score REAL,
                band REAL,
                details_json TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS grammar_stats (
                topic TEXT PRIMARY KEY,
                attempts INTEGER NOT NULL DEFAULT 0,
                correct INTEGER NOT NULL DEFAULT 0
            )
        """)
        conn.commit()
        conn.close()


def save_session(module: str, topic: str, score=None, max_score=None, band=None, details=None):
    with DB_LOCK:
        conn = sqlite3.connect(DB_PATH)
        conn.execute(
            "INSERT INTO sessions (created_at, module, topic, score, max_score, band, details_json) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                datetime.now().strftime("%Y-%m-%d %H:%M"),
                module,
                topic,
                score,
                max_score,
                band,
                json.dumps(details or {}),
            ),
        )
        conn.commit()
        conn.close()


def update_grammar_stat(topic: str, is_correct: bool):
    with DB_LOCK:
        conn = sqlite3.connect(DB_PATH)
        conn.execute(
            "INSERT INTO grammar_stats (topic, attempts, correct) VALUES (?, 1, ?) "
            "ON CONFLICT(topic) DO UPDATE SET attempts = attempts + 1, correct = correct + ?",
            (topic, 1 if is_correct else 0, 1 if is_correct else 0),
        )
        conn.commit()
        conn.close()


def get_progress_summary():
    with DB_LOCK:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        recent = [
            dict(row)
            for row in conn.execute(
                "SELECT id, created_at, module, topic, score, max_score, band FROM sessions ORDER BY id DESC LIMIT 25"
            ).fetchall()
        ]
        g_stats = [
            dict(row)
            for row in conn.execute(
                "SELECT topic, attempts, correct FROM grammar_stats ORDER BY topic ASC"
            ).fetchall()
        ]
        speaking_avg = conn.execute(
            "SELECT AVG(band) FROM sessions WHERE module='speaking' AND band IS NOT NULL"
        ).fetchone()[0]
        writing_avg = conn.execute(
            "SELECT AVG(band) FROM sessions WHERE module='writing' AND band IS NOT NULL"
        ).fetchone()[0]
        total_sessions = conn.execute("SELECT COUNT(*) FROM sessions").fetchone()[0]
        conn.close()

    return {
        "total_sessions": total_sessions,
        "speaking_avg_band": round(speaking_avg, 1) if speaking_avg else None,
        "writing_avg_band": round(writing_avg, 1) if writing_avg else None,
        "grammar_stats": g_stats,
        "recent_sessions": recent,
    }


class IeltsHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Keep terminal clean unless debugging
        pass

    def _send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8")
        return json.loads(raw)

    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/models":
            return self._send_json(list_models())

        if path == "/api/content":
            return self._send_json({
                "speaking": SPEAKING_TOPICS,
                "grammar": GRAMMAR_DRILLS,
                "grammar_lessons": GRAMMAR_LESSONS,
                "grammar_guide": GRAMMAR_GUIDE,
                "writing": WRITING_PROMPTS,
                "reading": READING_PASSAGES,
                "listening": LISTENING_SCRIPTS,
            })

        if path == "/api/lessons":
            return self._send_json({"lessons": THEMED_LESSONS})

        if path == "/api/progress":
            return self._send_json(get_progress_summary())

        if path == "/api/grammar/topics":
            topics = sorted({d["topic"] for d in GRAMMAR_DRILLS})
            return self._send_json({"topics": topics})

        # Serve static UI files
        rel = "index.html" if path in ("/", "") else path.lstrip("/")
        target = (STATIC_DIR / rel).resolve()
        if not str(target).startswith(str(STATIC_DIR.resolve())) or not target.is_file():
            self.send_error(404, "Not found")
            return

        mime, _ = mimetypes.guess_type(str(target))
        content = target.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", f"{mime or 'application/octet-stream'}; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path

        try:
            data = self._read_json()
        except Exception as e:
            return self._send_json({"error": f"Invalid JSON: {e}"}, status=400)

        try:
            if path == "/api/speaking/reply":
                model = data.get("model", "llama3.1:8b")
                part = data.get("part", "Part 1")
                topic_title = data.get("topic_title", "General")
                history = data.get("history", [])
                user_answer = data.get("user_answer", "").strip()
                next_q = data.get("next_question")
                reply = examiner_reply_and_followup(model, part, topic_title, history, user_answer, next_q)
                return self._send_json({"reply": reply})

            if path == "/api/speaking/evaluate":
                model = data.get("model", "llama3.1:8b")
                part = data.get("part", "Part 1")
                topic_title = data.get("topic_title", "General")
                qa_pairs = data.get("qa_pairs", [])
                speech_stats = data.get("speech_stats", {})
                result = evaluate_speaking_session(model, part, topic_title, qa_pairs, speech_stats)
                band = result.get("overall_band")
                try:
                    band_num = float(band) if band is not None else None
                except Exception:
                    band_num = None
                save_session("speaking", f"{part}: {topic_title}", band=band_num, details=result)
                return self._send_json(result)

            if path == "/api/speaking/generate-topic":
                model = data.get("model", "llama3.1:8b")
                part = data.get("part", "part1")
                interest = data.get("interest", "")
                topic = generate_ai_speaking_topic(model, part, interest)
                return self._send_json(topic)

            if path == "/api/grammar/answer":
                topic = data.get("topic", "General")
                is_correct = bool(data.get("is_correct", False))
                update_grammar_stat(topic, is_correct)
                return self._send_json({"ok": True})

            if path == "/api/grammar/generate":
                model = data.get("model", "llama3.1:8b")
                topic = data.get("topic", "07 - Articles")
                drill = generate_ai_grammar_drill(model, topic)
                return self._send_json(drill)

            if path == "/api/writing/evaluate":
                model = data.get("model", "llama3.1:8b")
                task_type = data.get("task_type", "Task 2")
                prompt_text = data.get("prompt", "")
                essay_text = data.get("essay", "")
                result = evaluate_writing_submission(model, task_type, prompt_text, essay_text)
                band = result.get("overall_band")
                try:
                    band_num = float(band) if band is not None else None
                except Exception:
                    band_num = None
                save_session("writing", task_type, band=band_num, details=result)
                return self._send_json(result)

            if path == "/api/writing/generate":
                model = data.get("model", "llama3.1:8b")
                task_kind = data.get("task_kind", "Task 2")
                return self._send_json(generate_ai_writing_prompt(model, task_kind))

            if path == "/api/reading/generate":
                model = data.get("model", "llama3.1:8b")
                topic_hint = data.get("topic", "")
                return self._send_json(generate_ai_reading_passage(model, topic_hint))

            if path == "/api/listening/generate":
                model = data.get("model", "llama3.1:8b")
                topic_hint = data.get("topic", "")
                return self._send_json(generate_ai_listening_dialogue(model, topic_hint))

            if path == "/api/quiz/save":
                module = data.get("module", "reading")
                topic = data.get("topic", "Practice")
                score = float(data.get("score", 0))
                max_score = float(data.get("max_score", 1))
                save_session(module, topic, score=score, max_score=max_score)
                return self._send_json({"ok": True})

            return self._send_json({"error": "Unknown endpoint"}, status=404)
        except Exception as e:
            return self._send_json({"error": str(e)}, status=500)


def run_server(host="127.0.0.1", port=8090):
    init_db()
    ThreadingHTTPServer.allow_reuse_address = False
    server = ThreadingHTTPServer((host, port), IeltsHandler)
    print(f"IELTS Practice Studio running at http://{host}:{port}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down IELTS Practice Studio.")
        server.server_close()


if __name__ == "__main__":
    run_server()
