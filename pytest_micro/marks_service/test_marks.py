from db.connection import get_connection

def add_marks(student_id, subject, marks):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO marks (student_id, subject, marks) VALUES (%s, %s, %s)",
            (student_id, subject, marks)
        )

        conn.commit()

        cursor.close()
        conn.close()

        return {"message": "Marks added successfully"}

    except Exception as e:
        return {"error": str(e)}