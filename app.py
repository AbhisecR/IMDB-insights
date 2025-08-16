from flask import Flask, render_template, request, redirect, url_for, flash
from pathlib import Path
import pandas as pd

from src.db import get_db_path, exec_script, query_df

app = Flask(__name__)
app.secret_key = "dev-secret"  

SQL_DIR = Path(__file__).resolve().parent / "sql"
CREATE_SQL = (SQL_DIR / "create_tables.sql").read_text()
DATA_SQL = (SQL_DIR / "sample_data.sql").read_text()

QUERIES = [
    {
        "id": "q1",
        "title": "Top 5 highest-rated movies",
        "sql": "SELECT title, rating FROM Movies ORDER BY rating DESC LIMIT 5;"
    },
    {
        "id": "q2",
        "title": "Sci-Fi movies released after 2010",
        "sql": "SELECT title, release_year, genre FROM Movies WHERE release_year > 2010 AND genre = 'Sci-Fi';"
    },
    {
        "id": "q3",
        "title": "Actors by number of movies",
        "sql": "SELECT A.name, COUNT(MA.movie_id) AS movies_count FROM Actors A JOIN Movie_Actors MA ON A.actor_id = MA.actor_id GROUP BY A.name ORDER BY movies_count DESC;"
    },
    {
        "id": "q4",
        "title": "Average movie rating per director",
        "sql": "SELECT D.name, ROUND(AVG(M.rating),2) AS avg_rating FROM Directors D JOIN Movie_Directors MD ON D.director_id = MD.director_id JOIN Movies M ON MD.movie_id = M.movie_id GROUP BY D.name ORDER BY avg_rating DESC;"
    },
    {
        "id": "q5",
        "title": "Actor pairs who acted together more than once",
        "sql": "SELECT A1.name AS Actor1, A2.name AS Actor2, COUNT(*) AS movies_together FROM Movie_Actors MA1 JOIN Movie_Actors MA2 ON MA1.movie_id = MA2.movie_id AND MA1.actor_id < MA2.actor_id JOIN Actors A1 ON MA1.actor_id = A1.actor_id JOIN Actors A2 ON MA2.actor_id = A2.actor_id GROUP BY A1.name, A2.name HAVING COUNT(*) > 1;"
    },
    {
        "id": "q6",
        "title": "Most popular genre (by movie count)",
        "sql": "SELECT genre, COUNT(*) AS total_movies FROM Movies GROUP BY genre ORDER BY total_movies DESC LIMIT 1;"
    },
    {
        "id": "q7",
        "title": "Youngest actor in Titanic",
        "sql": "SELECT A.name, (strftime('%Y','now') - A.birth_year) AS age_now FROM Actors A JOIN Movie_Actors MA ON A.actor_id = MA.actor_id JOIN Movies M ON MA.movie_id = M.movie_id WHERE M.title = 'Titanic' ORDER BY A.birth_year DESC LIMIT 1;"
    },
    {
        "id": "q8",
        "title": "Movies where an actor was also the director",
        "sql": "SELECT M.title, A.name FROM Movies M JOIN Movie_Actors MA ON M.movie_id = MA.movie_id JOIN Movie_Directors MD ON M.movie_id = MD.movie_id JOIN Actors A ON MA.actor_id = A.actor_id JOIN Directors D ON MD.director_id = D.director_id WHERE A.name = D.name;"
    }
]

def db_initialized():
    return get_db_path().exists()

@app.route('/init')
def init_db():
    exec_script(CREATE_SQL)
    exec_script(DATA_SQL)
    flash("Database initialized with sample data.", "success")
    return redirect(url_for('index'))

@app.route('/', methods=['GET', 'POST'])
def index():
    if not db_initialized():
        exec_script(CREATE_SQL)
        exec_script(DATA_SQL)
        flash("Database auto-initialized with sample data.", "info")

    results_html = None
    selected_id = None

    if request.method == 'POST':
        selected_id = request.form.get('query_id')
        q = next((q for q in QUERIES if q['id'] == selected_id), None)
        if not q:
            flash("Invalid query selected.", "error")
        else:
            try:
                df = query_df(q['sql'])
                results_html = df.to_html(index=False, classes='table table-striped')
            except Exception as e:
                flash(f"Query failed: {e}", "error")

    return render_template('index.html', queries=QUERIES, results_html=results_html, selected_id=selected_id)

if __name__ == '__main__':
    app.run(debug=True)
