import sqlite3
from langchain.tools import tool

@tool
def  add_note(title: str, content:str):
     """save a new note in SQLite database."""
     conn=sqlite3.connect("notes.db")
     cursor=conn.cursor()

     cursor.execute("INSERT INTO notes (title,content) VALUES(?,?)",(title,content))
     conn.commit()

     conn.close()
