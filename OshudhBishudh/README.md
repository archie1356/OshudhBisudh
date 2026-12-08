# OshudhBishudh – Bangla Voice Care Companion
Backend: Python 3 (standard library only). Frontend: vanilla JS in `public/`.

Run: `docker compose up --build`, then open http://localhost:3000 (Chrome recommended for bn-IN speech).
Without Docker: `python server.py`.

No keys needed. Without a mic, use Guardian dashboard > Demo panel to type what the senior says.
`WISPR_API_KEY` is optional; if unset the app uses browser speech recognition and shows "key not set".
