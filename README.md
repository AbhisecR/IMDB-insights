# 🎬 Mini IMDb — Flask + SQLite + SQL Analytics

A small Flask app that creates a **mini IMDb database** (Movies, Actors, Directors, cast) in **SQLite**, 
loads **sample data**, and lets you run curated **SQL analytics queries** from a web UI.

## ✨ Features
- One-click **DB initialize/reset** (creates tables and loads sample data)
- Run **prebuilt SQL queries** from the dashboard
- View results in a nice HTML table
- Lightweight: Flask + SQLite, no external services

## 🗂 Project Structure
```
imdb_flask_sql_app/
├─ app.py
├─ requirements.txt
├─ instance/imdb.db          # auto-created at first run or via /init
├─ sql/
│  ├─ create_tables.sql
│  └─ sample_data.sql
├─ src/
│  └─ db.py
├─ templates/
│  └─ index.html
└─ static/
   └─ main.css
```

## 🚀 Quick Start
```bash
# 1) Create & activate a virtualenv (optional but recommended)
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the app
export FLASK_APP=app.py   # Windows PowerShell: $env:FLASK_APP="app.py"
flask run

# OR simply:
python app.py
```

Open the app at: http://127.0.0.1:5000

### Initialize / Reset the Database
Click **“Initialize / Reset DB”** in the top-right of the UI, or visit:
```
http://127.0.0.1:5000/init
```
This will create tables and load sample data.

## 🧠 Prebuilt Analytics (SQL)
- Top 5 highest-rated movies
- Movies released after 2010 in Sci-Fi
- Actors by number of movies
- Average movie rating per director
- Actor pairs who acted together more than once
- Most popular genre (by count)
- Youngest actor in a given movie (Titanic)
- Movies where an actor was also the director

## 📌 Notes
- SQLite DB file is stored in `instance/imdb.db` (git-ignored by default).
- You can edit/add queries in `app.py` under the `QUERIES` list.

---


