import mysql.connector
from mysql.connector import Error

class DBConnection:
    def __init__(self, host, user, password, database):
        try:
            self.conn = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database
            )
            self.cursor = self.conn.cursor()
            print("Database connected successfully")
        except Error as err:
            print(f"Error: {err}")
            self.conn = None
            self.cursor = None

    def get_connection(self):
        return self.conn

    def get_cursor(self):
        return self.cursor

    def commit(self):

        if self.conn:
            self.conn.commit()
    def close_connection(self):
        if self.conn:
            self.conn.close()
            print("Database connection closed manually")
