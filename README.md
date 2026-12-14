# Expense Tracker

A small web app for recording income and expenses, built with Flask and SQLite.

## Features

- Add income and expense transactions with a category, note and date
- See all transactions, newest first
- See total income, total expense and balance
- Delete a transaction
- View a monthly report of income and expense totals

## Tech Stack

- **Language:** Python 3
- **Framework:** Flask
- **Database:** SQLite (through Python's built-in `sqlite3` module)

## Getting Started

### Prerequisites

- Python 3 with `pip`

### Installation

From the project folder:

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Run

```bash
python app.py
```

Then open http://127.0.0.1:5000.

On start, the app creates the tables in `expense.db` if they don't exist and adds the default categories if there are none.

Run it with `python app.py` from the project folder. `flask run` skips the database setup, and `schema.sql` is looked up in the current folder.

## Pages and Routes

| Route          | Method    | Purpose                        |
|----------------|-----------|--------------------------------|
| `/`            | GET       | Transaction list and totals    |
| `/add`         | GET, POST | Add a transaction              |
| `/delete/<id>` | GET       | Delete a transaction           |
| `/report`      | GET       | Monthly income and expense     |

## Database

**categories**

| Column | Type    | Notes       |
|--------|---------|-------------|
| id     | INTEGER | Primary key |
| name   | TEXT    | Required    |

**transactions**

| Column      | Type    | Notes                          |
|-------------|---------|--------------------------------|
| id          | INTEGER | Primary key                    |
| type        | TEXT    | `income` or `expense`          |
| amount      | REAL    | Required                       |
| category_id | INTEGER | Refers to `categories.id`      |
| note        | TEXT    | Free text                      |
| date        | TEXT    | Required, `YYYY-MM-DD`         |

Default categories: Food, Travel, Rent, Shopping, Salary, Other.

## Project Structure

```
.
expense-tracker/
├── app.py              # Routes and database setup
├── schema.sql          # Table definitions
├── requirements.txt    # Dependencies
├── README.md
├── .gitignore
├── static/
│   └── style.css       # Page styling
└── templates/
    ├── index.html      # Transaction list and totals
    ├── add.html        # Add transaction form
    └── report.html     # Monthly report
```

## Limitations

- For local use only: there is no login, and debug mode is on.
- Transactions can't be edited.
- Categories can't be managed from the app.
- Input is not validated on the server.
- Deleting uses a GET request with no CSRF protection.
  
