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
    database.c.execute("INSERT INTO users (email, password) VALUES (?, ?)",(data.email, data.password))
    database.con.commit()
    user_id = database.c.lastrowid
    return {
        "message": "User registered successfully",
        "id": user_id,
        "email": data.email
    }

@app.post("/balance")
def balance(data: models.Balance):
    check_id = database.c.execute("SELECT * FROM users WHERE user_id = ?", (data.user_id,)).fetchone()
    if not check_id:
       raise HTTPException(status_code=404, detail="User not found")
    check_email = database.c.execute("SELECT * FROM users WHERE user_id = ? AND email = ?", (data.user_id, data.email)).fetchone()
    if not check_email:
       raise HTTPException(status_code=404, detail="Check email and try again")
    check_password = database.c.execute("SELECT * FROM users WHERE user_id = ? AND email = ? AND password = ?", (data.user_id, data.email, data.password)).fetchone()
    if not check_password:
       raise HTTPException(status_code=404, detail="Check password and try again")
    database.c.execute("SELECT balance FROM users WHERE user_id = ?", (data.user_id,))
    row = database.c.fetchone()
    balance = row[0] if row else "Error"
    return {"balance": balance}

@app.post("/transaction")
def make_transaction(data: models.TransactionCreate):
    check_id = database.c.execute("SELECT * FROM users WHERE user_id = ?", (data.user_id,)).fetchone()
    if not check_id:
       raise HTTPException(status_code=404, detail="User not found")
    check_email = database.c.execute("SELECT * FROM users WHERE user_id = ? AND email = ?", (data.user_id, data.email)).fetchone()
    if not check_email:
       raise HTTPException(status_code=404, detail="Check email and try again")
    check_password = database.c.execute("SELECT * FROM users WHERE user_id = ? AND email = ? AND password = ?", (data.user_id, data.email, data.password)).fetchone()
    if not check_password:
       raise HTTPException(status_code=404, detail="Check password and try again")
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

@app.post("/income")
def get_current_month_income(data: models.Income):
    check_id = database.c.execute("SELECT * FROM users WHERE user_id = ?", (data.user_id,)).fetchone()
    if not check_id:
       raise HTTPException(status_code=404, detail="User not found")
    check_email = database.c.execute("SELECT * FROM users WHERE user_id = ? AND email = ?", (data.user_id, data.email)).fetchone()
    if not check_email:
       raise HTTPException(status_code=404, detail="Check email and try again")
    check_password = database.c.execute("SELECT * FROM users WHERE user_id = ? AND email = ? AND password = ?", (data.user_id, data.email, data.password)).fetchone()
    if not check_password:
       raise HTTPException(status_code=404, detail="Check password and try again")
    now = datetime.now()
    total = 0

    database.c.execute("""
        SELECT amount, date
        FROM transactions
        WHERE user_id = ?
          AND type = 'income'
    """, (data.user_id,))

    for row in database.c.fetchall():
        amount, date_str = row
        tx_date = datetime.strptime(date_str, "%Y-%m-%d")
        if tx_date.year == now.year and tx_date.month == now.month:
            total += amount

    return total

@app.post("/expense")
def get_current_month_expense(data: models.Expense):
    check_id = database.c.execute("SELECT * FROM users WHERE user_id = ?", (data.user_id,)).fetchone()
    if not check_id:
       raise HTTPException(status_code=404, detail="User not found")
    check_email = database.c.execute("SELECT * FROM users WHERE user_id = ? AND email = ?", (data.user_id, data.email)).fetchone()
    if not check_email:
       raise HTTPException(status_code=404, detail="Check email and try again")
    check_password = database.c.execute("SELECT * FROM users WHERE user_id = ? AND email = ? AND password = ?", (data.user_id, data.email, data.password)).fetchone()
    if not check_password:
       raise HTTPException(status_code=404, detail="Check password and try again")
    now = datetime.now()
    total = 0

    database.c.execute("""
        SELECT amount, date
        FROM transactions
        WHERE user_id = ?
          AND type = 'expense'
    """, (data.user_id,))

    for row in database.c.fetchall():
        amount, date_str = row
        tx_date = datetime.strptime(date_str, "%Y-%m-%d")
        if tx_date.year == now.year and tx_date.month == now.month:
            total += amount

    return total