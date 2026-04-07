import sqlite3

#db connection creation
conn=sqlite3.connect("tasks.db",check_same_thread=False)
cursor=conn.cursor()

#create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
 id INTEGER PRIMARY KEY AUTOINCREMENT,
    task TEXT
    )
""")
conn.commit()

def add_task(task:str):
     cursor.execute("INSERT INTO tasks (task) VALUES (?)", (task,))
     conn.commit()
     return f"Task added: {task}"

def list_tasks():
    cursor.execute("SELECT task FROM tasks")
    rows=cursor.fetchall()

    if not rows:
        return "No tasks found"
    return "\n".join([f"{row[0]}" for row in rows])

def add_note(note:str):
    cursor.execute("INSERT INTO tasks (task) VALUES (?)", (f"NOTE: {note}",))
    conn.commit()
    return f"Note added: {note}"

def list_notes():
    cursor.execute("SELECT task FROM tasks WHERE task LIKE 'NOTE%'")
    rows=cursor.fetchall()

    if not rows:
        return "No notes found"
    return "\n".join([f"{row[0]}" for row in rows])

def plan_day():
    tasks=[
        "Study AI",
        "Work on project",
        "Revise ML concepts"
    ]
    for task in tasks:
        cursor.execute("INSERT INTO tasks (task) VALUES(?)",(task,))
        conn.commit()

        return "Day planned with all tasks:\n" + "\n".join(tasks)