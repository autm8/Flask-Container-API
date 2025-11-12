import sqlite3
DATABASE = 'app_data/database.db'
from flask import g


def get_table_columns(db, table_name):
    systemKey = db.execute(f"PRAGMA table_info('{table_name}')").fetchall()
    for i in systemKey:
        for x in i:
            print(x, end=", ")
        print("")