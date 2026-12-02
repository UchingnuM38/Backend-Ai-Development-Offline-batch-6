
CREATE DATABASE college;
drop DATABASE college;
create TABLE students(
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT not NULL
);

INSERT INTO students VALUES(1,'UCHINGNU MARMA',21);
INSERT INTO students VALUES(2,'USACHING MARMA',22);

DROP SCHEMA public CASCADE;
CREATE SCHEMA public;
