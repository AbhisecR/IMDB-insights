-- Movies Table
CREATE TABLE IF NOT EXISTS Movies (
    movie_id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    release_year INTEGER,
    genre TEXT,
    rating REAL
);

-- Actors Table
CREATE TABLE IF NOT EXISTS Actors (
    actor_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    birth_year INTEGER,
    gender TEXT
);

-- Directors Table
CREATE TABLE IF NOT EXISTS Directors (
    director_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    birth_year INTEGER
);

-- Movie-Actors Relationship
CREATE TABLE IF NOT EXISTS Movie_Actors (
    movie_id INTEGER,
    actor_id INTEGER,
    role TEXT,
    PRIMARY KEY (movie_id, actor_id),
    FOREIGN KEY (movie_id) REFERENCES Movies(movie_id),
    FOREIGN KEY (actor_id) REFERENCES Actors(actor_id)
);

-- Movie-Directors Relationship
CREATE TABLE IF NOT EXISTS Movie_Directors (
    movie_id INTEGER,
    director_id INTEGER,
    PRIMARY KEY (movie_id, director_id),
    FOREIGN KEY (movie_id) REFERENCES Movies(movie_id),
    FOREIGN KEY (director_id) REFERENCES Directors(director_id)
);
