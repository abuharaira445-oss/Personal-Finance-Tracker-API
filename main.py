from datetime import datetime
from fastapi import FastAPI, HTTPException
import database
import models
app = FastAPI()

@app.post("/user")
def register_user(data: models.User):
    database.c.execute("SELECT * FROM users WHERE email = ?", (data.email,))
    if database.c.fetchone():
        raise HTTPException(status_code=400, detail="Email already registered")
    database.c.execute("INSERT INTO users (email) VALUES (?)",(data.email,))
    database.con.commit()
    user_id = database.c.lastrowid
    return {
        "message": "User registered successfully",
        "id": user_id,
        "email": data.email
    }

@app.post("/balance")
def balance(user_id: int):
    database.c.execute("SELECT balance FROM users WHERE user_id = ?", (user_id,))
    row = database.c.fetchone()
    balance = row[0] if row else "Error"
    return {"balance": balance}

@app.post("/transaction")
def make_transaction(data: models.TransactionCreate):

    now = datetime.now().strftime('%Y-%m-%d')

    database.con.commit()
    if data.type == "income":
       database.c.execute("INSERT INTO transactions (user_id, amount, type, date) VALUES (?, ?, ?, ?)",
                       (data.user_id, data.amount, "income" , now))
       database.c.execute("UPDATE users SET balance = balance + ? WHERE user_id = ?",(data.amount, data.user_id))
    elif data.type == "expense":
        database.c.execute("INSERT INTO transactions (user_id, amount, type, date) VALUES (?, ?, ?, ?)",
                       (data.user_id, data.amount, "expense" , now))
        database.c.execute("UPDATE users SET balance = balance - ? WHERE user_id = ?", (data.amount, data.user_id,))
    else:
        raise HTTPException(status_code=400, detail="Invalid transaction type")
    database.con.commit()
    database.c.execute("SELECT transaction_id, user_id, amount, type, date FROM transactions ORDER BY transaction_id DESC LIMIT 1")
    tx = database.c.fetchone()
    return {
        "transaction_id": tx[0],
        "user_id": tx[1],
        "amount": tx[2],
        "type": tx[3],
        "date": tx[4]
    }

@app.post("/income/{user_id}")
def get_current_month_income(user_id):
    now = datetime.now()
    total = 0

    database.c.execute("""
        SELECT amount, date
        FROM transactions
        WHERE user_id = ?
          AND type = 'income'
    """, (user_id,))

    for row in database.c.fetchall():
        amount, date_str = row
        tx_date = datetime.strptime(date_str, "%Y-%m-%d")
        if tx_date.year == now.year and tx_date.month == now.month:
            total += amount

    return total

@app.post("/expense/{user_id}")
def get_current_month_expense(user_id):
    now = datetime.now()
    total = 0

    database.c.execute("""
        SELECT amount, date
        FROM transactions
        WHERE user_id = ?
          AND type = 'expense'
    """, (user_id,))

    for row in database.c.fetchall():
        amount, date_str = row
        tx_date = datetime.strptime(date_str, "%Y-%m-%d")
        if tx_date.year == now.year and tx_date.month == now.month:
            total += amount

    return total