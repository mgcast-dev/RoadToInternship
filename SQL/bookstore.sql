PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS authors (
  author_id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  country TEXT
);
CREATE TABLE IF NOT EXISTS publishers (
  publisher_id INTEGER PRIMARY KEY,
  name TEXT NOT NULL UNIQUE,
  country TEXT
);
CREATE TABLE IF NOT EXISTS books (
  book_id INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  year INTEGER,
  price REAL,
  author_id INTEGER NOT NULL REFERENCES authors(author_id),
  publisher_id INTEGER NOT NULL REFERENCES publishers(publisher_id)
);
CREATE TABLE IF NOT EXISTS customers (
  customer_id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  city TEXT
);
CREATE TABLE IF NOT EXISTS orders (
  order_id INTEGER PRIMARY KEY,
  customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
  book_id INTEGER NOT NULL REFERENCES books(book_id),
  qty INTEGER NOT NULL,
  order_date TEXT
);

INSERT INTO authors VALUES (1,'Ana Roca','Spain'),(2,'Marc Soler','Spain'),(3,'Lucía Vidal','Chile');
INSERT INTO publishers VALUES (1,'Edicions Nord','Spain'),(2,'Andes Press','Chile'),(3,'Libros del Sur','Argentina');
INSERT INTO books VALUES
 (1,'El mar de hierro',2001,18.5,1,1),
 (2,'Viento de cal',1998,12.0,1,2),
 (3,'Ciudad Lunar',2015,22.0,3,1),
 (4,'Notas del Puerto',2010,9.5,3,3),
 (5,'Atlas Sin Norte',2019,15.0,1,2);
INSERT INTO customers VALUES (1,'Jordi Pons','Barcelona'),(2,'Eva Ruiz','Madrid'),(3,'Tomás Ferrer','Valencia');
INSERT INTO orders VALUES
 (1,1,1,2,'2026-10-01'),
 (2,1,3,1,'2026-10-05'),
 (3,2,4,3,'2026-10-07'),
 (4,2,5,1,'2026-10-10');