"""OshudhBishudh backend: zero-dependency Python server.
Serves the static frontend and keeps in-memory care state shared by Senior and Guardian views."""
import json, os, threading, copy
from datetime import datetime, timezone
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path

PORT = int(os.environ.get("PORT", 3000))
PUBLIC = Path(__file__).parent / "public"
LOCK = threading.Lock()

OCR_MEDS = [
    {"id": "amlo", "name": "Amlodipine", "look": "white round tablet", "slot": "lunch"},
    {"id": "metf", "name": "Metformin", "look": "oval yellow tablet", "slot": "dinner"},
    {"id": "vitd", "name": "Vitamin D", "look": "red capsule", "slot": "morning"},
]


def fresh():
    return {"meds": [], "taken": {}, "log": [], "symptoms": [], "alert": None,
            "needsCheck": None, "transcript": [],
            "contacts": {"guardian": "", "doctor": "", "hospital": ""}}


S = fresh()


def now():
    return datetime.now().strftime("%I:%M %p").lstrip("0")


def add_log(kind, msg):
    S["log"].insert(0, {"t": now(), "type": kind, "msg": msg})


def ocr(_):
    S["meds"] = copy.deepcopy(OCR_MEDS)
    add_log("setup", "Prescription parsed: 3 medicines")
    return S


def contacts(b):
    S["contacts"].update({k: str(b.get(k, ""))[:30] for k in S["contacts"] if k in b})
    add_log("setup", "Emergency contacts saved")
    return S


def dose(b):
    slot = b.get("slot")
    taken = [m for m in S["meds"] if not slot or m["slot"] == slot]
    for m in taken:
        S["taken"][m["id"]] = now()
    add_log("dose", "Taken (%s)" % ", ".join(m["name"] for m in taken))
    return S


def symptom(b):
    S["symptoms"].insert(0, {"t": now(), "tag": b.get("tag"), "said": b.get("said")})
    add_log("symptom", "Symptom: %s" % b.get("tag"))
    return S


def needs_check(b):
    S["needsCheck"] = {"t": now(), "why": b.get("why")}
    add_log("needs-check", b.get("why"))
    return S


def escalate(b):
    c = S["contacts"]
    targets = [("Primary Guardian", c["guardian"]), ("Family Doctor", c["doctor"]),
               ("Nearest Hospital", c["hospital"])]
    S["alert"] = {
        "t": datetime.now(timezone.utc).isoformat(),
        "reason": b.get("reason"),
        "gps": b.get("gps") or "Location unavailable (demo)",
        "calls": [{"who": w, "num": n or "(not set)", "status": "Simulated call + SMS sent"}
                  for w, n in targets],
    }
    add_log("EMERGENCY", b.get("reason"))
    return S


def say(b):
    S["transcript"].insert(0, {"t": now(), "who": b.get("who"), "text": b.get("text")})
    del S["transcript"][30:]
    return S


def clear(key):
    def f(_):
        S[key] = None
        return S
    return f


def reset(_):
    global S
    S = fresh()
    return S


ROUTES = {
    ("GET", "/api/state"): lambda _: S,
    ("GET", "/api/config"): lambda _: {"wisprKeySet": bool(os.environ.get("WISPR_API_KEY"))},
    ("POST", "/api/ocr"): ocr, ("POST", "/api/contacts"): contacts,
    ("POST", "/api/dose"): dose, ("POST", "/api/symptom"): symptom,
    ("POST", "/api/needs-check"): needs_check, ("POST", "/api/clear-check"): clear("needsCheck"),
    ("POST", "/api/escalate"): escalate, ("POST", "/api/ack"): clear("alert"),
    ("POST", "/api/say"): say, ("POST", "/api/reset"): reset,
}
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css"}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _handle(self):
        path = self.path.split("?")[0]
        fn = ROUTES.get((self.command, path))
        if fn:
            length = int(self.headers.get("Content-Length") or 0)
            try:
                body = json.loads(self.rfile.read(length) or b"{}")
            except ValueError:
                body = {}
            with LOCK:
                data = json.dumps(fn(body)).encode()
            return self._send(200, data, "application/json")
        rel = "index.html" if path == "/" else path.lstrip("/")
        f = (PUBLIC / rel).resolve()
        if PUBLIC.resolve() not in f.parents or not f.is_file():  # block path traversal
            return self._send(404, b"Not found", "text/plain")
        self._send(200, f.read_bytes(), TYPES.get(f.suffix, "application/octet-stream"))

    do_GET = do_POST = _handle

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    print("OshudhBishudh on :%d" % PORT, flush=True)
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
