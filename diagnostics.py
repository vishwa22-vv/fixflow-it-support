import sqlite3

DB_NAME = 'fixflow.db'

def get_categories():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT category FROM issues')
    categories = [row[0] for row in cursor.fetchall()]
    conn.close()
    return categories

def get_issues_by_category(category):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT id, title, question FROM issues WHERE category = ?', (category,))
    issues = cursor.fetchall()
    conn.close()
    return issues

def get_solutions_for_issue(issue_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT id, step, times_worked, times_failed
        FROM solutions
        WHERE issue_id = ?
        ORDER BY (times_worked - times_failed) DESC
    ''', (issue_id,))
    solutions = cursor.fetchall()
    conn.close()
    return solutions

def record_feedback(solution_id, worked):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    if worked:
        cursor.execute('UPDATE solutions SET times_worked = times_worked + 1 WHERE id = ?', (solution_id,))
    else:
        cursor.execute('UPDATE solutions SET times_failed = times_failed + 1 WHERE id = ?', (solution_id,))
    conn.commit()
    conn.close()

def log_ticket(issue_title, status, notes=""):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO ticket_logs (issue_title, status, notes)
        VALUES (?, ?, ?)
    ''', (issue_title, status, notes))
    conn.commit()
    conn.close()