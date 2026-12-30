# Notes for AI agents

This is a demo project for a fictional business. All names, prices, contacts and data are sample data.

- Read `README.md` first. The site language is Hungarian; keep it unless the user asks otherwise.
- Before changing anything, ask the user one question at a time about their own business (`src/content.py`, `src/tokens.css`, `src/static/` hold the content).
- Replace every sample name, address, price and contact. Never invent testimonials, results or numbers.
- Keep secrets in `.env.local`, never in the repository.
- Local address: http://localhost:4176
- Run after every change:

```bash
python3 src/build.py
python3 tools/check.py
python3 -m http.server 4176 -d out/szilke
```
