import sqlite3 
conn = sqlite3.connect("Hiring.db")
cursor = conn.cursor()
cursor.execute(""" 
               CREATE TABLE IF NOT EXISTS Hiring(
               id INTEGER PRIMARY KEY, 
               name TEXT,
               position TEXT,
               qualification TEXT,
               experience INTEGER
               )
               """)
conn.commit()
print("Table created successfully.")