import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG


def get_connection():
    """
    Returns a new MySQL database connection
    """
    try:
        con = mysql.connector.connect(**DB_CONFIG)
        return con
    except Error as e:
        print("Database connection error:", e)
        return None
