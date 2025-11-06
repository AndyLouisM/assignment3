# STUDENT NAME: ANDY LOUIS
# STUDENT ID: 101299139

import psycopg
import sys
from datetime import date

# === DATABASE CONNECTION ===
# edit these values to match PostgreSQL setup
#
db_params = {
    "host": "localhost",
    "dbname": "Assignment3Q1",
    "user": "postgres",     # change if user is different
    "password": "231982",   # change if password is different
    "port": "5432"
}
# ==============================

# funcion that will do the postgreSQL query
def execute_query(sql, params=None, fetch=None):
    conn = None
    results = None
    try:
        conn = psycopg.connect(**db_params)
        cursor = conn.cursor()
        cursor.execute(sql, params)

        if fetch == "all":
            results = cursor.fetchall()
        elif fetch == "one":
            results = cursor.fetchone()

        conn.commit()

    except psycopg.Error as e:
        print(f"Database error: {e}", file=sys.stderr)
    finally:
        if conn and not conn.closed:
            conn.close()
    return results


#get all the students
def getAllStudents():
    print("Retrieving all students:")
    sql = 'SELECT student_id, first_name, last_name, email, enrollment_date FROM "Q1".students ORDER BY student_id'
    students = execute_query(sql, fetch="all")
    if students:
        for s in students:
            print(s)
    else:
        print("No students found.")
    print()
    return students


# add a student
def addStudent(first_name, last_name, email, enrollment_date):
    print(f"Adding student: {first_name} {last_name}")
    sql = """
        INSERT INTO "Q1".students (first_name, last_name, email, enrollment_date)
        VALUES (%s, %s, %s, %s)
    """
    execute_query(sql, (first_name, last_name, email, enrollment_date))
    print(f"Added student: {first_name} {last_name}")
    print()


#update a student's email
def updateStudentEmail(student_id, new_email):
    print(f"Updating email for student ID {student_id}")
    sql = 'UPDATE "Q1".students SET email = %s WHERE student_id = %s'
    execute_query(sql, (new_email, student_id))
    print(f"Updated email for student ID {student_id} to {new_email}")
    print()


#delete a student
def deleteStudent(student_id):
    print(f"Deleting student ID {student_id}")
    sql = 'DELETE FROM "Q1".students WHERE student_id = %s'
    execute_query(sql, (student_id,))
    print(f"Deleted student ID {student_id}")
    print()



#reset the database to its original state for a fresh start
def reset_students():
    print("Resetting students table")
    # Delete all rows
    execute_query('DELETE FROM "Q1".students')
    
    # Reset the sequence for the student_id column
    execute_query('ALTER TABLE "Q1".students ALTER COLUMN student_id RESTART WITH 1;')
    
    # Insert the 3 students
    execute_query('''
        INSERT INTO "Q1".students (first_name, last_name, email, enrollment_date) VALUES
        ('John', 'Doe', 'john.doe@example.com', '2023-09-01'),
        ('Jane', 'Smith', 'jane.smith@example.com', '2023-09-01'),
        ('Jim', 'Beam', 'jim.beam@example.com', '2023-09-02');
    ''')
    
    print("Reset: 3 students added and sequence reset.")
    print()


# main function
def main():
    print("Testing PostgreSQL Integration")
    print()

    # reset table and show initial students
    reset_students()
    
    print("Initial students in the database:")
    getAllStudents()

    # add a new student with correct info
    addStudent("Test", "Student", "test.student@example.com", date(2024, 8, 15))
    getAllStudents()

    # update a new student with correct info
    updateStudentEmail(1, "john.d.new@example.com")
    getAllStudents()

    # Delete a student with student number as parameter
    deleteStudent(2)
    getAllStudents()


# Run main
if __name__ == "__main__":
    main()