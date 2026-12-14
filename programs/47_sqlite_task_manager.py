import sqlite3
db=sqlite3.connect("tasks.db"); db.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY,title TEXT,done INTEGER DEFAULT 0)")
while True:
 c=input("add/list/done/quit: ")
 if c=="quit": break
 if c=="add": db.execute("INSERT INTO tasks(title) VALUES(?)",(input("Task: "),)); db.commit()
 elif c=="list": print(db.execute("SELECT * FROM tasks").fetchall())
 elif c=="done": db.execute("UPDATE tasks SET done=1 WHERE id=?",(int(input("ID: ")),)); db.commit()
db.close()
