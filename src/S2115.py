from mysql.connector import connection
import os

if __name__ == "__main__":
    password = os.getenv('DB_PASSWORD')
    if not password:
        raise ValueError("DB_PASSWORD fehlt")
    db = connection.MySQLConnection(host='localhost', user='sonarsource', password=password)
    db.close()

class MyClass(object):
    def __init__(self):
        self.message = 'Hello'
    



def myfunc(param):
    print(param.test())  


#adding something for commit
if param is not None:
    print(param.test())
