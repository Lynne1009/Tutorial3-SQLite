import sqlite3 

# Connect to database
db = sqlite3.connect("students.db")
db.execute("PRAGMA foreign_keys = ON;")
cursor = db.cursor()

# Create tables
cursor.execute ("""
CREATE TABLE student(
    student_ID INT PRIMARY KEY,
    name TEXT,
    age INT 
);
""")

cursor.execute("""
CREATE TABLE registered_courses(
    student_ID INT,
    course_ID INT,
    PRIMARY KEY(student_ID, course_ID)
);
""")

cursor.execute("""
CREATE TABLE grades(
    student_ID INT,
    course_ID INT,
    grade REAL,
    PRIMARY KEY(student_ID, course_ID)
);
""")

# Insert sample data
student_ID = 2026
name = "SQLite"
age = 3

cursor.execute(
    "INSERT INTO student VALUES (?, ?, ?)",
    (student_ID, name, age)
)

course_ID1 = 230
course_ID2 = 350

cursor.execute(
    "INSERT INTO registered_courses VALUES (?, ?)",
    (student_ID, course_ID1)
)

cursor.execute(
    "INSERT INTO registered_courses VALUES (?, ?)",
    (student_ID, course_ID2)
)

cursor.execute(
    "INSERT INTO grades VALUES (?, ?, ?)",
    (student_ID, course_ID1, 85)
)

cursor.execute(
    "INSERT INTO grades VALUES (?, ?, ?)",
    (student_ID, course_ID2, 93)
)

db.commit()

# Query 1: Max grade 
cursor.execute("""
SELECT student_ID, course_ID, grade
FROM grades
WHERE student_ID = ?
ORDER BY grade DESC
LIMIT 1;
""", (student_ID,))

print("Max grade:", cursor.fetchone())

# Query 2: Average grade 
cursor.execute("""
SELECT AVG(grade)
FROM grades
WHERE student_ID = ?;
""", (student_ID,))
print("Average grade:", cursor.fetchone())

db.close()
