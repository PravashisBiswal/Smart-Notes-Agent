import sqlite3
from langchain.tools import tool

@tool
def delete_notes(note_id:int):
     """delete an existing  notes uisng  its  ID"""

     conn=sqlite3.connect("notes.db")
     cursor=conn.cursor()
     cursor.execute("""
DELETE from notes WHERE id=?""",(note_id))

     conn.commit()

     if cursor.rowcount==0:
          conn.close()

          return "No note  found with  this  id "
     return f"Note ID {note_id} deleted  sucessfully"
