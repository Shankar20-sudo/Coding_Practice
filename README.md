# NeuralLab — AI Engineering Studio (live visualizer MVP)

## What's new in this version
- Live-as-you-type source analysis for common Python assignments.
- Three.js 3D variable nodes, heap-object nodes and reference edges.
- Live binding inspector that explains assignments, aliases and common mutations (`append`, `extend`, `add`, `update`).
- Python execution in-browser using Pyodide and SQL execution using SQLite/WASM.
- Practice paths, random challenges, execution output, local progress tracking.
- Optional Supabase authentication/cloud progress scaffold and FastAPI mentor endpoint scaffold.

## Run locally
1. Install Python 3.10+.
2. From this project folder run: `python -m http.server 5500 --directory frontend`
3. Open `http://localhost:5500` in a browser with internet access (runtime libraries load from CDNs).
4. Optional backend: `cd backend && pip install -r requirements.txt && uvicorn main:app --reload --port 8000`.

## Live visualizer scope
The live 3D graph is a lightweight source analyzer for common assignment patterns, list/dict/tuple literals, aliases, scalar literals and common mutation methods. It updates as code is typed. It is not yet a complete Python parser, full heap inspector, or statement-by-statement runtime debugger. Unsupported expressions are labelled as expressions; use Run to execute the code in Pyodide. A future version should add Python AST instrumentation and runtime snapshots for exact execution state.

## Supabase setup
1. Create a Supabase project and run `supabase_schema.sql` in its SQL editor.
2. Copy `frontend/config.example.js` to `frontend/config.js` and enter the project URL and anon/public key.
3. Include `<script src="config.js"></script>` before the main inline script in `frontend/index.html`.
4. Configure allowed auth redirect URLs. Never put a Supabase service-role key in frontend code.

## Production checklist
This is an MVP starter, not a publicly deployed production SaaS. Before launch, configure production hosting, HTTPS, CORS allowlist, secrets, monitoring, backups, privacy policy, terms, account deletion, rate limits, and billing. The AI mentor endpoint is a placeholder; add a provider adapter and keep its API key server-side. Do not run arbitrary user code on your server without hardened isolated execution infrastructure.

## Project structure
- `frontend/index.html` — complete responsive web app
- `frontend/config.example.js` — Supabase config template
- `backend/main.py` — FastAPI health and mentor scaffold
- `backend/requirements.txt` — backend dependencies
- `backend/Dockerfile` — container build
- `supabase_schema.sql` — per-user progress table with RLS
