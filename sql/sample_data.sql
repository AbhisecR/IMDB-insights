-- Movies
INSERT INTO Movies (movie_id, title, release_year, genre, rating) VALUES
(1, 'Inception', 2010, 'Sci-Fi', 8.8),
(2, 'The Dark Knight', 2008, 'Action', 9.0),
(3, 'Interstellar', 2014, 'Sci-Fi', 8.6),
(4, 'Titanic', 1997, 'Romance', 7.8),
(5, 'The Wolf of Wall Street', 2013, 'Drama', 8.2);

-- Actors
INSERT INTO Actors (actor_id, name, birth_year, gender) VALUES
(1, 'Leonardo DiCaprio', 1974, 'Male'),
(2, 'Joseph Gordon-Levitt', 1981, 'Male'),
(3, 'Elliot Page', 1987, 'Female'),
(4, 'Christian Bale', 1974, 'Male'),
(5, 'Kate Winslet', 1975, 'Female'),
(6, 'Matthew McConaughey', 1969, 'Male');

-- Directors
INSERT INTO Directors (director_id, name, birth_year) VALUES
(1, 'Christopher Nolan', 1970),
(2, 'James Cameron', 1954),
(3, 'Martin Scorsese', 1942);

-- Movie_Actors
INSERT INTO Movie_Actors (movie_id, actor_id, role) VALUES
(1, 1, 'Cobb'),
(1, 2, 'Arthur'),
(1, 3, 'Ariadne'),
(2, 4, 'Bruce Wayne'),
(3, 6, 'Cooper'),
(4, 1, 'Jack Dawson'),
(4, 5, 'Rose DeWitt Bukater'),
(5, 1, 'Jordan Belfort');

-- Movie_Directors
INSERT INTO Movie_Directors (movie_id, director_id) VALUES
(1, 1),
(2, 1),
(3, 1),
(4, 2),
(5, 3);
