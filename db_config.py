import mysql.connector

def get_db_connection():

    connection = mysql.connector.connect(
      
      host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
      user = "BEWnQgt9fU7Zdut.root",
      password = "VTwt5Qd3MPelbbbb",
      database = "student_task_manager1",
      port =4000
    )
    return connection
