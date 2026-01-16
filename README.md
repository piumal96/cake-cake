# Cake & Cake Management System

A Python-based desktop application for managing a cake outlet, including order management, ingredient tracking, recipes, stock management, and outlet sales.

## Prerequisites

- **Python 3.11** or higher
- **MySQL Server**

## 1. Environment Setup

It is recommended to use a standard Python virtual environment.

### Windows
```bash
# 1. Create a virtual environment named 'venv'
python -m venv venv

# 2. Activate the environment
venv\Scripts\activate

# 3. Install required packages
pip install mysql-connector-python tkcalendar pillow reportlab
```

### macOS / Linux
```bash
# 1. Create a virtual environment named 'venv'
python3 -m venv venv

# 2. Activate the environment
source venv/bin/activate

# 3. Install required packages
pip install mysql-connector-python tkcalendar pillow reportlab
```

## 2. Database Configuration

The database configuration is located in `config.py`. You need to update this file with your MySQL credentials.

Open `config.py` and modify the `DB_CONFIG` dictionary:

```python
# config.py

DB_CONFIG = {
    "host": "localhost",       # Database host (usually localhost)
    "user": "root",            # Your MySQL username
    "password": "YOUR_PASSWORD", # <--- CHANGE THIS to your MySQL password
    "database": "cake_outlet"  # Database name
}
```

## 3. Database Setup

You need to create the database and tables before running the application.

1.  Open your MySQL client (Workbench, Command Line, etc.).
2.  Create the database if it doesn't exist:
    ```sql
    CREATE DATABASE cake_outlet;
    USE cake_outlet;
    ```
3.  Run the `schema.sql` file provided in this project to create all the necessary tables.

    **Option A: Using Command Line**
    ```bash
    mysql -u root -p cake_outlet < schema.sql
    ```
    Enter your password when prompted.

    **Option B: Using MySQL Workbench**
    1. Open MySQL Workbench and connect to your server.
    2. Go to **File** > **Open SQL Script...**
    3. Select `schema.sql` from the project folder.
    4. Click the lightning bolt icon ⚡ to execute the script.

## 4. Running the Application

Once the environment is active and the database is set up, you can run the application:

```bash
# Make sure your environment is activated
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Run the main application
python app.py
```

## Project Structure

- `app.py`: Entry point of the application.
- `home.py`: Main dashboard.
- `order.py`: Order management module.
- `management.py`: Inventory and recipe management module.
- `outlet_sale.py`: POS system for outlet sales.
- `report.py`: Reporting module.
- `config.py`: Configuration settings (Database & UI).
- `db.py`: Database connection helper.
- `logo.jpeg`: Application logo.
- `schema.sql`: Database schema script.
