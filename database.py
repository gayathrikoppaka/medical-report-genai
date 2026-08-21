import sqlite3


DB_NAME = "medical_reports.db"


def get_connection():
    """
    Creates and returns a SQLite database connection.
    """
    return sqlite3.connect(DB_NAME)


def create_table():
    """
    Creates the reports table if it does not already exist.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_age INTEGER,
            gender TEXT,
            symptoms TEXT,
            diagnosis TEXT,
            medical_history TEXT,
            report_type TEXT,
            generated_report TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


def save_report(
    age,
    gender,
    symptoms,
    diagnosis,
    medical_history,
    report_type,
    generated_report
):
    """
    Saves patient input and generated report into SQLite.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO reports (
            patient_age,
            gender,
            symptoms,
            diagnosis,
            medical_history,
            report_type,
            generated_report
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        age,
        gender,
        symptoms,
        diagnosis,
        medical_history,
        report_type,
        generated_report
    ))

    conn.commit()
    conn.close()


def get_all_reports():
    """
    Returns all saved reports.
    Newest reports appear first.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            patient_age,
            gender,
            symptoms,
            diagnosis,
            medical_history,
            report_type,
            generated_report,
            created_at
        FROM reports
        ORDER BY id DESC
    """)

    reports = cursor.fetchall()

    conn.close()

    return reports


def get_report_by_id(report_id):
    """
    Retrieves one report using its ID.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            patient_age,
            gender,
            symptoms,
            diagnosis,
            medical_history,
            report_type,
            generated_report,
            created_at
        FROM reports
        WHERE id = ?
    """, (report_id,))

    report = cursor.fetchone()

    conn.close()

    return report


def delete_report(report_id):
    """
    Deletes one report from the database.
    """

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM reports WHERE id = ?",
        (report_id,)
    )

    conn.commit()
    conn.close()