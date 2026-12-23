import sqlite3

def seed_data():


    conn = sqlite3.connect('fixflow.db')
    cursor = conn.cursor()

    # 1. Seed issues
    issues = [
        ('Network', 'Wi-Fi Disconnecting Frequently', 'Is the router nearby and firmware up to date?'),
        ('Hardware', 'Laptop Not Booting Up', 'Is the charging indicator light on?'),
        ('Software', 'Application Freezing on Startup', 'Did you try restarting the application as admin?')
    ]
    cursor.executemany('''
        INSERT INTO issues (category, title, question)
        VALUES (?, ?, ?)
    ''', issues)

    # 2. Seed solutions
    solutions = [
        (1, 'Restart the router and wireless adapter.', 5, 1),
        (1, 'Flush DNS and renew IP address settings.', 3, 2),
        (2, 'Perform a hard reset by holding the power button for 15 seconds.', 4, 1),
        (2, 'Test with a known working charger or wall outlet.', 8, 0),
        (3, 'Clear application cache and temporary files.', 6, 2),
        (3, 'Reinstall the application with the latest patch.', 7, 1)
    ]
    cursor.executemany('''
        INSERT INTO solutions (issue_id, step, times_worked, times_failed)
        VALUES (?, ?, ?, ?)
    ''', solutions)

    # 3. Seed ticket logs
    logs = [
        ('Wi-Fi Disconnecting Frequently', 'Resolved', 'User restarted router, issue fixed.'),
        ('Laptop Not Booting Up', 'Pending', 'Waiting for user to test with another charger.')
    ]
    cursor.executemany('''
        INSERT INTO ticket_logs (issue_title, status, notes)
        VALUES (?, ?, ?)
    ''', logs)

    conn.commit()
    conn.close()

if __name__ == '__main__':
    seed_data()