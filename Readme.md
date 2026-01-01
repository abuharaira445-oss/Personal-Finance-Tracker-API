# Personal Finance API (FastAPI)

A simple **Personal Finance Management API** built with **FastAPI** and **SQLite**.
This API allows users to register, manage balances, record income/expenses, and view current month summaries.

## Features

* User registration
* Secure user validation using `user_id`, `email`, and `password`
* Check current balance
* Add income and expense transactions
* Automatically update user balance
* Get **current month income**
* Get **current month expense**

## Tech Stack

* **Python 3**
* **FastAPI**
* **SQLite**
* **Pydantic**
* **Uvicorn**

## Project Structure

```
.
├── main.py            # FastAPI application
├── database.py        # Database connection & cursor
├── models.py          # Pydantic models
├── README.md
```

---

## Database Schema (Example)

### `users` table

| Column   | Type         |
| -------- | ------------ |
| user_id  | INTEGER (PK) |
| email    | TEXT         |
| password | TEXT         |
| balance  | INTEGER      |

### `transactions` table

| Column         | Type                        |
| -------------- | --------------------------- |
| transaction_id | INTEGER (PK)                |
| user_id        | INTEGER                     |
| amount         | INTEGER                     |
| type           | TEXT (`income` / `expense`) |
| date           | TEXT (`YYYY-MM-DD`)         |

---

## Installation & Setup

1. **Clone the repository**

```bash
git clone <your-repo-url>
cd <project-folder>
```

2. **Create virtual environment (optional but recommended)**

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install fastapi uvicorn
```

4. **Run the server**

```bash
uvicorn main:app --reload
```

5. **Open API Docs**

```
http://127.0.0.1:8000/docs
```

## API Endpoints

### Register User

**POST** `/user`

```json
{
  "email": "test@example.com",
  "password": "123456"
}
```

### Get Balance

**POST** `/balance`

```json
{
  "user_id": 1,
  "email": "test@example.com",
  "password": "123456"
}
```

### Create Transaction

**POST** `/transaction`

```json
{
  "user_id": 1,
  "email": "test@example.com",
  "password": "123456",
  "amount": 500,
  "type": "income"
}
```

**Transaction Types**

* `income`
* `expense`

### Current Month Income

**POST** `/income`

```json
{
  "user_id": 1,
  "email": "test@example.com",
  "password": "123456"
}
```

### Current Month Expense

**POST** `/expense`

```json
{
  "user_id": 1,
  "email": "test@example.com",
  "password": "123456"
}
```

## License

This project is open-source and free to use for learning purposes.