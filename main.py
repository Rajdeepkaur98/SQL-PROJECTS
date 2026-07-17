import sqlite3 
import project  
  
def add_candidate(id, name, position, qualification, experience):
    conn = sqlite3.connect("Hiring.db")
    cursor = conn.cursor()
    cursor.execute("""
                   INSERT INTO Hiring (id, name, position, qualification, experience) 
                   VALUES (?, ?, ?, ?, ?)
                   """, (id, name, position, qualification, experience))
    conn.commit()
    print("Candidate added successfully.")

def view_candidates():
    conn = sqlite3.connect("Hiring.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Hiring")
    rows = cursor.fetchall()
    for row in rows:
        print(row)  

def update_candidate(id, name, position, qualification, experience):  
    conn = sqlite3.connect("Hiring.db")
    cursor = conn.cursor()
    cursor.execute("""
                   UPDATE Hiring 
                   SET name = ?, position = ?, qualification = ?, experience = ? 
                   WHERE id = ?
                   """, (name, position, qualification, experience, id))
    conn.commit()
    print("Candidate updated successfully.")        

def delete_candidate(id):
    conn = sqlite3.connect("Hiring.db")
    cursor = conn.cursor()
    cursor.execute("""
                   DELETE FROM Hiring WHERE id = ?
                   """, (id, ))
    conn.commit()
    print("Candidate deleted successfully.")    

def search_candidate(id):
    conn = sqlite3.connect("Hiring.db")
    cursor = conn.cursor()
    cursor.execute("""
                   SELECT * FROM Hiring WHERE id = ?
                   """, (id, ))
    rows = cursor.fetchall()
    for row in rows:
        print(row)
