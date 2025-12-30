import sqlite3

con = sqlite3.connect('database.db', check_same_thread=False)
c = con.cursor()

c.execute('''CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                email TEXT UNIQUE,
                password TEXT,
                balance REAL DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
          )''')
con.commit()

# c.execute('''DROP TABLE IF EXISTS users''')
# con.commit()

c.execute('''CREATE TABLE IF NOT EXISTS transactions (
            transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            type TEXT,
            date TEXT,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
          )''')
con.commit()

# c.execute('''DROP TABLE IF EXISTS transactions''')
# con.commit()

# c.execute("ALTER TABLE users ADD COLUMN password TEXT;")
# con.commit()
