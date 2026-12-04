create database student_task_manager;

use student_task_manager;

create table students
(
student_id int primary key auto_increment,
first_name varchar(100),
last_name varchar(100),
gender varchar(20),
mobile_number varchar(20),
email varchar(100),
course_name varchar(100),
admission_date date
);

insert into students
(
first_name,
last_name,
gender,
mobile_number,
email,
course_name,
admission_date
)
values
(
'sanskar',
'patil',
'Male',
'7798959321',
'sanskarpatil3195@test.com',
'python',
CURDATE()
);

select * from students;

CREATE TABLE attendance
(
  attendance_id INT PRIMARY KEY AUTO_INCREMENT,
  student_id INT,
  attendance_date DATE,
  attendance_status VARCHAR(20),
  FOREIGN KEY (student_id)
  REFERENCES students (student_id)
  );
  
  
  create table tasks
  (
     task_id int auto_increment primary key,
     task_name  varchar(100) not null,
     due_date date,
     maximum_marks int not null default 100,
     task_description text
   );  
  
  
  show databases;
  
  show tables;
  
   describe tasks;
   
   ALTER TABLE attendance
   ADD COLUMN remarks TEXT;
  
  
  SELECT 
		students.first_name,
        students.last_name,
        attendance.attendance_date,
        attendance.attendance_status
	FROM attendance
    INNER JOIN students
    ON attendance.student_id = students.student_id;
    
    CREATE TABLE student_tasks
(
    student_task_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT,
    task_id INT,
    marks_obtained INT,
    submission_date DATE,
    submission_status VARCHAR(50),
    remarks text,
    FOREIGN KEY (student_id)
    REFERENCES students(student_id),
    FOREIGN KEY (task_id)
    REFERENCES tasks(task_id)
);

Alter table student_tasks
add column obtained_marks int;

show tables;

describe student_tasks;
Select*from student_tasks;

CREATE TABLE users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100),
    password VARCHAR(100),
    full_name VARCHAR(200)
);

INSERT INTO users (username, password, full_name)
VALUES ('admin', 'admin123', 'System Administrator');

       
  
  
  