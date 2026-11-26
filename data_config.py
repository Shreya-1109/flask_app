import sqlite3 as sq
con=sq.connect("flask.db")
cur=con.cursor()
#cur.execute("create table registers(id INTEGER PRIMARY KEY AUTOINCREMENT, name varchar(10), email varchar(10), password varchar(10))")
#cur.execute("ALTER TABLE registers ADD COLUMN contact VARCHAR(10)")
cur.execute("insert into registers (name,email,password,contact) values (?,?,?,?)", ["python","p@gmail.com",123,999999999])

con.commit()
con.close()
