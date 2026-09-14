CREATE TABLE IF NOT EXISTS services (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    url TEXT NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'up'
);

INSERT INTO services (name, url, status)
VALUES
    ('frontend', 'http://frontend', 'up'),
    ('backend', 'http://backend:8000', 'up');
