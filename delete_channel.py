import sqlite3

db_path = 'anime_bot.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

with open('delete_output.txt', 'w', encoding='utf-8') as f:
    cursor.execute('SELECT * FROM mandatory_channels')
    channels = cursor.fetchall()
    f.write("Hozirgi kanallar:\n")
    for ch in channels:
        f.write(str(ch) + "\n")

    cursor.execute('DELETE FROM mandatory_channels WHERE name LIKE "%ANITOX%"')
    conn.commit()

    cursor.execute('SELECT * FROM mandatory_channels')
    channels = cursor.fetchall()
    f.write("\nO'chirilgandan keyin:\n")
    for ch in channels:
        f.write(str(ch) + "\n")

    f.write("\nANITOX CHANEL o'chirildi!")


conn.close()