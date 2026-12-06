from flask import Flask, render_template, request,redirect,session

from db_config import get_db_connection

# Create Flask app
app=Flask(__name__)

app.secret_key='student_task_manager'
@app.before_request
def require_login():

    if request.endpoint in ('login', 'static'):
        return

    if 'username' not in session:
        return redirect('/login')

# login page
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        connection = get_db_connection()

        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM users WHERE username = %s AND password = %s"
        cursor.execute(query, (username, password))

        user = cursor.fetchone()

        # Check credentials
        if user:
               session['username'] = username
                return redirect('/')
        else:
            error_message = 'Invalid username or password'
            return render_template('login.html', error_message=error_message)

    return render_template(
        'login.html',
        error_message=None
    )
    
    # logout route
@app.route('/logout/')
def logout():
    session.clear()
    return redirect('/login')

@app.route('/')
def home():
    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total_students = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total_tasks = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM attendance")
    total_attendance = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM student_task1")
    total_assignments = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return render_template(
        'index.html',
        total_students=total_students,
        total_tasks=total_tasks,
        total_attendance=total_attendance,
        total_assignments=total_assignments
    )

#Add Student Page     
@app.route('/add_student/', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']

        connection = get_db_connection()
        cursor = connection.cursor()
        query = "INSERT INTO students (first_name, last_name, gender, mobile_number, email, course_name,admission_date) VALUES (%s, %s, %s, %s, %s, %s,CURDATE())"
        cursor.execute(query, (first_name, last_name, gender, mobile_number, email, course_name))
        connection.commit()
        cursor.close()
        connection.close()
        return redirect('/students')

    return render_template('add_student.html')

#All Students Page
@app.route('/students')
def students():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    student_list = cursor.fetchall()
    cursor.close()
    connection.close()
    return render_template('students.html', students=student_list)
#Edit Student Page
@app.route('/edit_student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):

    #create db connection
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    #check form submission
    if request.method == 'POST':

        #get form data
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']



        #Sql Update Query

        query = "UPDATE students SET first_name=%s, last_name=%s, gender=%s, mobile_number=%s, email=%s, course_name=%s WHERE student_id=%s"

        #execute query
        cursor.execute(query, (first_name, last_name, gender, mobile_number, email, course_name, student_id))

        #Save changes
        connection.commit()

        #close connection
        cursor.close()

        connection.close()

        return redirect('/students')

    #Fetch existing student data
    query = "SELECT * FROM students WHERE student_id=%s"

    #execute query
    cursor.execute(query, (student_id,))

    #fetch single student record
    student = cursor.fetchone()

    #close connection
    cursor.close()
    connection.close()

    #load edit page
    return render_template('edit_student.html', student=student)

#Delete student
@app.route('/delete_student/<int:student_id>')
def delete_student(student_id):

    #Create database connection
    connection = get_db_connection()

    # Create cursor object
    cursor = connection.cursor()

    # SQL delete query
    query = """
        DELETE FROM students
        WHERE student_id = %s
    """

    # Execute query
    cursor.execute(query, (student_id,))


    # Save changes
    connection.commit()

    #close database connection
    cursor.close()
    connection.close()

    # Redirect to student list page
    return redirect('/students')

# Attendance Page
@app.route('/attendance', methods= ['GET','POST'])
def attendance():

    # Create database connection
    connection = get_db_connection()

    #Create cursor object
    cursor = connection.cursor(dictionary=True)

    # Save attendance details from the attendance form
    if request.method == 'POST':

        #Get from data
        student_id = request.form['student_id']
        attendance_date = request.form['attendance_date']
        attendance_status = request.form['attendance_status']
        remarks = request.form.get('remarks','')

        # SQL insert query
        query ="""
            INSERT INTO attendance
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
            VALUES
            (%s, %s, %s, %s)
        """

        # Execute query
        cursor.execute(
            query,
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
        )

        # save changes
        connection.commit()

        # redirect to attendance page
        return redirect('/attendance')

    # Fetch all students
    query = """
        SELECT *
        FROM students
        ORDER BY first_name ASC
    """

    cursor.execute(query)

    # Fetch students
    student_list = cursor.fetchall()

    # Close connection
    cursor.close()
    connection.close()


    # Load Page
    return render_template(
        'attendance.html',
        students=student_list
    )

# Attendance report page
@app.route('/attendance_report')
def attendance_report():

    # Create database connection
    connection =get_db_connection()

    #create cursor object
    cursor = connection.cursor(dictionary=True)

    # SQL query with INNER JOIN 
    query = """
        SELECT 

            attendance.attendance_id,
            attendance.attendance_date,
            attendance.attendance_status,
            attendance.remarks,

            students.first_name,
            students.last_name,
            students.course_name

        FROM attendance

        INNER JOIN students
            ON attendance.student_id = students.student_id

        ORDER BY attendance.attendance_id DESC    
    """

    # Execute query
    cursor.execute(query)

    # Fetch records
    attendance_list = cursor.fetchall()

    #Close connection 
    cursor.close()

    connection.close()

    # Page Load
    return render_template(
        'attendance_report.html',
         attendance_records=attendance_list
    )

# Add Task Page
@app.route('/add_task/', methods=['GET', 'POST'])
def add_task():

    # Create database connection
    connection = get_db_connection()

    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # Save task details from the form
    if request.method == 'POST':

        # Get form data
        task_name = request.form['task_name']
        task_description = request.form['task_description']
        maximum_marks = request.form['maximum_marks']

        query = """
            INSERT INTO tasks
            (
                task_name,
                task_description,
                maximum_marks
            )
            VALUES (%s, %s, %s)
        """

        # Execute query
        cursor.execute(
            query,
            (
                task_name,
                task_description,
                maximum_marks
            )
        )

        # Save changes
        connection.commit()

        # Close connection
        cursor.close()
        connection.close()

        # Redirect to all tasks page
        return redirect('/tasks')

    # Close connection
    cursor.close()
    connection.close()

    # Load add task page
    return render_template('add_task.html')


# All Tasks Page
@app.route('/tasks/')
def tasks():

    # Create database connection
    connection = get_db_connection()

    # Create cursor object
    cursor = connection.cursor(dictionary=True)

    # Fetch all tasks
    query = """
        SELECT *
        FROM tasks
        ORDER BY task_id DESC
    """

    # Execute query
    cursor.execute(query)

    # Fetch task records
    task_list = cursor.fetchall()

    # Close connection
    cursor.close()
    connection.close()

    # Load tasks page
    return render_template(
        'task.html',
        tasks=task_list
    )
    
    
# assign task to student
@app.route('/assign_task',methods=['GET','POST'])
def assign_task():

    # create database connection
    connection = get_db_connection()

    #cursor object
    cursor = connection.cursor(dictionary=True)

    # save assignment 
    if request.method == 'POST' :

        # get from data
        student_id = request.form['student_id']
        task_id = request.form['task_id']
        submission_status= request.form['submission_status']
        marks_obtained = request.form['marks_obtained']
        remarks = request.form['remarks']

        # SQL INSERT query
        query = """
            INSERT INTO student_task1
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                submission_date,
                remarks
            )
            VALUES
            (%s, %s, %s, %s, CURDATE(),  %s)
        """

        cursor.execute(
            query,
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks
            )
        )

        #save changes
        connection.commit()

        #Redirect page to the student tasks report page
        return redirect('/student_tasks')

    # Fetch student list
    cursor.execute("""
        SELECT * from students
        ORDER BY first_name ASC
    """)

    student_list = cursor.fetchall()

    # fetch tasks list
    cursor.execute("""
        SELECT * FROM  tasks
        ORDER BY tasks_name ASC
    """)

    task_list = cursor.fetchall()

    # close connection
    cursor.close()

    connection.close()

    # load page
    return render_template(
        'assign_task.html',
        students=student_list,
        tasks=task_list
    )




# student tasks report page
@app.route('/student_tasks')
def student_tasks():


    connection = get_db_connection()

    cursor = connection.cursor(dictionary=True)

    # SQL query with multiple joins
    query = """
        SELECT

            student_task.student_task_id,
            student_task.submission_status,
            student_task.marks_obtained,
            student_task.submission_date,
            student_task.remarks,

            students.first_name,
            students.last_name,

            tasks.task_name,
            tasks.maximum_marks

        FROM student_task1

        INNER JOIN students
            ON student_task1.student_id = students.student_id

        INNER JOIN tasks
            ON student_task1.task_id = tasks.task_id

        ORDER BY student_task1.student_task_id DESC            



    """

    # Execute query
    cursor.execute(query)
 
   # Fetch aasignment records
    task_records = cursor.fetchall()
    
    # close connection
    cursor.close()
    
    connection.close()
    
    # Load page 
    return render_template(
    'student_tasks.html',
    task_record=task_records
    )
    
 # Attendance Summary Page
@app.route('/attendance_summary/')
def attendance_summary():

    # Create database connection
    coonection = get_db_connection()

    #create cursor object
    cursor = coonection.cursor(dictionary=True)

    # SQL summary query
    query = """
        SELECT

                attendance_date,

                COUNT(attendance_id) AS total_records,

                SUM(
                    CASE
                        WHEN attendance_status = 'Present'
                        THEN 1
                        ELSE 0
                    END
                ) AS total_present,
                SUM(
                    CASE
                        WHEN attendance_status = 'absent'
                        THEN 1
                        ELSE 0
                    END
                ) AS total_absent

            FROM attendance

            GROUP BY attendance_date

            ORDER BY attendance_date DESC                
    """ 

    # excute query
    cursor.execute(query)

    #fetch attendance records
    attendance_summary_records = cursor.fetchall()

    #close connection
    cursor.close()

    coonection.close()




    return render_template(
        'attendance_summary.html',
        attendance_summary_records=attendance_summary_records
    ) 
  
  # Student Performance Report 
@app.route('/performance_report')
def performance_report():

    #Create database connection
    connection =get_db_connection()

    #create cursor object
    cursor= connection.cursor(dictionary=True)

    #SQL query with GROUP BY and aggregate functions
    query="""
        SELECT

            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name,

            COUNT(student_task1.student_task_id) AS total_tasks,

            SUM(student_task1.marks_obtained) AS total_marks,

            AVG(student_task1.marks_obtained) AS average_marks,

            SUM(
                 CASE
                      WHEN student_task1.submission_status = 'submitted'
                      THEN 1
                      ELSE 0
                END
            ) AS submitted_tasks

            FROM students

            LEFT JOIN student_task1
                ON students.student_id = student_task1.student_id

            GROUP BY
                students.student_id,
                students.first_name,
                students.last_name,
                students.course_name

            ORDER BY total_marks DESC        
    """
 
     # Execute query
    cursor.execute(query)

    # fetch report data
    performance_report = cursor.fetchall()

    cursor.close()

    connection.close()


    return render_template(
        'performance_report.html',
        performance_report=performance_report

    )
  
# navbar page
@app.route('/navbar')
def navbar():
    return render_template('navbar.html')

if __name__=='__main__':
    app.run(debug=True)
