import pymysql

def get_connection():
    return pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='faith',
        port=3306,
        database='expense_tracker',
        cursorclass=pymysql.cursors.DictCursor
    )
