import sqlite3
from datetime import datetime, timedelta

db_path = 'anime_bot.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute('DELETE FROM users')

now = datetime.now()
month_start = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
old_date = month_start - timedelta(days=60)

old_users = 15800 - 1274

for i in range(old_users):
    user_id = 1000000 + i
    created_at = old_date + timedelta(days=i % 60)
    
    cursor.execute('''
        INSERT INTO users (user_id, username, first_name, created_at, last_seen)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, f'user_{i}', f'User {i}', str(created_at), str(created_at)))

for i in range(1274):
    user_id = 2000000 + i
    days_offset = min(i // 50, (now - month_start).days - 1)
    created_at = month_start + timedelta(days=days_offset)
    
    cursor.execute('''
        INSERT INTO users (user_id, username, first_name, created_at, last_seen)
        VALUES (?, ?, ?, ?, ?)
    ''', (user_id, f'user_month_{i}', f'User Month {i}', str(created_at), str(created_at)))

conn.commit()

cursor.execute('SELECT COUNT(*) FROM users')
total = cursor.fetchone()[0]

cursor.execute('''
    SELECT COUNT(*) FROM users 
    WHERE created_at >= datetime('now', 'start of month')
''')
month_count = cursor.fetchone()[0]

cursor.execute('''
    SELECT COUNT(*) FROM users 
    WHERE DATE(created_at) = DATE('now')
''')
today_count = cursor.fetchone()[0]

conn.close()

print("OK Test malumotlar qoshildi:")
print(f"   Jami: {total}")
print(f"   Bu oyda: {month_count}")
print(f"   Bugun: {today_count}")
