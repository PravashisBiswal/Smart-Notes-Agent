import  sqlite3
from langchain.tools import tool

@tool
def  update_notes(note_id:int,title:str,content:str):
     """update an existing  notes using  its ID."""

     conn=sqlite3.connect("notes_db")
     cursor=conn.cursor()

     cursor.execute("""
     UPDATE notes SET title=?, content=? WHERE id=?

""",("title,content,note_id"))
     conn.commit()

     if cursor.rowcount==0:
          conn.close()
          return "no note  found with this  id."
     return f"Note ID{note_id} updated sucessfully"