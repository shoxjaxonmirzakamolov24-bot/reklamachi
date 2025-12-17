import sqlite3
import time

DB_FILE = "advertisements.db"

def init_db():
    """Initialize the database with required tables."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS ads (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT NOT NULL,
        content TEXT NOT NULL,
        caption TEXT,
        position INTEGER NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS state (
        id INTEGER PRIMARY KEY,
        last_sent_position INTEGER DEFAULT 0
    )
    ''')

    cursor.execute('''
    INSERT OR IGNORE INTO state (id, last_sent_position) VALUES (1, 0)
    ''')
    
    conn.commit()
    conn.close()

def add_ad(type, content, caption):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("SELECT COALESCE(MAX(position), 0) + 1 FROM ads")
    next_position = cursor.fetchone()[0]

    cursor.execute('''
    INSERT INTO ads (type, content, caption, position) VALUES (?, ?, ?, ?)
    ''', (type, content, caption, next_position))

    conn.commit()
    conn.close()

def get_all_ads():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute('SELECT id, type, content, caption, position FROM ads ORDER BY position')
    ads = cursor.fetchall()

    conn.close()
    return ads

def delete_ad(ad_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute('DELETE FROM ads WHERE id = ?', (ad_id,))
    conn.commit()
    conn.close()

def get_next_ad():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute('SELECT last_sent_position FROM state WHERE id = 1')
    last_position = cursor.fetchone()[0]

    cursor.execute('''
    SELECT id, type, content, caption, position FROM ads
    WHERE position > ?
    ORDER BY position ASC LIMIT 1
    ''', (last_position,))
    
    next_ad = cursor.fetchone()

    if not next_ad:  # Circular loop to the first ad
        cursor.execute('''
        SELECT id, type, content, caption, position FROM ads
        ORDER BY position ASC LIMIT 1
        ''')
        next_ad = cursor.fetchone()

    conn.close()
    return next_ad

def update_last_sent_position(position):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute('''
    UPDATE state SET last_sent_position = ? WHERE id = 1
    ''', (position,))
    
    conn.commit()
    conn.close()