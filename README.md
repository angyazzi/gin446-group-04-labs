# GIN446 – Web Programming · Lab Reports

Group 04: Angy Azzi, Dia Maria Dekess, Elsa Bou Kheir · USEK School of Engineering · Fall 2026

A static website with every GIN446 lab and assignment: the full write-up, the code, the screenshots and, where the lab runs in a browser, a live demo.

```
index.html              hub page listing every lab
assets/                 shared CSS and JS for the report pages
labs/<lab>/index.html   one report page per lab
labs/<lab>/demo/        the lab's own files, served live
labs/reports/           original PDF reports
_build/                 optional: Markdown sources + build.py that regenerates the pages
render.yaml             Render settings (static site, no build step)
```

## Run it locally

Open the folder in VS Code and start **Live Server** on `index.html`, or run:

```bash
python3 -m http.server 8000
```

then open http://localhost:8000. (Lab 07 uses `fetch()`, which doesn't work when opening files directly with `file://`.)

## Put it on GitHub

1. On github.com, create a new **empty** repository, e.g. `gin446-labs` (no README, no .gitignore).
2. In this folder:

```bash
git init
git add .
git commit -m "GIN446 lab reports website"
git branch -M main
git remote add origin https://github.com/<your-username>/gin446-labs.git
git push -u origin main
```

## Put it on Render

1. On render.com: **New → Static Site** and connect the `gin446-labs` repository.
2. Build command: leave empty. Publish directory: `.`
3. **Create Static Site.** After about a minute you get `https://gin446-labs.onrender.com` (or similar).

Every `git push` redeploys automatically. Static sites on Render are free and don't sleep.

(Alternative: **New → Blueprint** and pick the repo; `render.yaml` already holds these settings.)

## Adding or editing a lab

Edit the HTML directly, or edit `_build/content/<lab>.md` and the `LABS` list in `_build/build.py`, then run:

```bash
python3 _build/build.py
```

It needs Python 3 and `pandoc`. Commit and push the regenerated pages.

## Lab 08 (Flask)

Lab 08 is a Python server, so it runs as a separate **Web Service** on Render (build `pip install -r requirements.txt`, start `gunicorn app:app`). Once it's deployed, paste its URL into `LAB08_LIVE_URL` in `_build/build.py` and rebuild: an "Open the Flask app" button appears on the Lab 08 page.
