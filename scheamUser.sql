-- Schema for data_history table
CREATE TABLE users_API (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lastQuery DATETIME,
    keyAPI TEXT,
    user TEXT
);