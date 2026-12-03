import sqlite3

#DATABASE  CONNECTION
def connect_db():
     conn=sqlite3.connect("notes.db")
     return conn
#CREATE NOTES TABLE
def create_table():
     conn=connect_db()
     cursor=conn.cursor()

     cursor.execute("""
          CREATE TABLE IF NOT EXISTS notes(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          title TEXT,
          content TEXT
          )


""")
     conn.commit()
     conn.close()
create_table()