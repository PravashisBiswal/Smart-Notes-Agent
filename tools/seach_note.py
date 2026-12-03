import sqlite3
from langchain.tools import tool

@tool
def search_notes(keyword:str):
     """search saved  topic using  a keyword in the  title and content"""

     conn=sqlite3.connect("notes.db")
     cursor=conn.cursor()
     cursor.execute("""SELECT*FROM notes
     WHERE title ? OR content LIKE ?
     """,(f"%{keyword}%",f"%{keyword}%"))
     results=cursor.fetchall()

     conn.close()

     if not results:
          return "No matching notes found"
     return str(results)