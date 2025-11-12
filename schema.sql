-- Schema for data_history table
CREATE TABLE data_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    data TEXT
);