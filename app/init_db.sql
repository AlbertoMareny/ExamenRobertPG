CREATE TABLE IF NOT EXISTS peliculas (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(100),
    director VARCHAR(100),
    puntuacion FLOAT
);

INSERT INTO peliculas (titulo, director, puntuacion) VALUES
('Inception', 'Christopher Nolan', 8.8),
('Pulp Fiction', 'Quentin Tarantino', 8.9),
('The Matrix', 'Lana Wachowski', 8.7),
('Interstellar', 'Christopher Nolan', 8.6);
