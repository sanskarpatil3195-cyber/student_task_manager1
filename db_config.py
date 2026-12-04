import mysql.connector

def get_db_connection():

    connection = mysql.connector.connect(
      
      host = "localhost",
      user = "BEWnQgt9fU7Zdut.root",
      password = "VTwt5Qd3MPelbbbb",
      database = "student_task_manager",
      port =4000
    )
    return connection
