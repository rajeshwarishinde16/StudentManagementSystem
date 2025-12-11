"""
Models for the Student Management System
Note: We're using MongoDB, so these are just reference models
The actual data structure is defined in mongodb.py
"""

class Student:
    """Student model structure"""
    def __init__(self, name, email, phone, course, grade, enrollment_date):
        self.name = name
        self.email = email
        self.phone = phone
        self.course = course
        self.grade = grade
        self.enrollment_date = enrollment_date


class Assignment:
    """Assignment model structure"""
    def __init__(self, title, description, course, due_date, total_marks, created_date):
        self.title = title
        self.description = description
        self.course = course
        self.due_date = due_date
        self.total_marks = total_marks
        self.created_date = created_date


class Submission:
    """Assignment submission model structure"""
    def __init__(self, assignment_id, student_id, student_name, submission_date, 
                 status, marks_obtained=None, feedback=None, submission_text=None):
        self.assignment_id = assignment_id
        self.student_id = student_id
        self.student_name = student_name
        self.submission_date = submission_date
        self.status = status  # 'pending', 'submitted', 'graded'
        self.marks_obtained = marks_obtained
        self.feedback = feedback
        self.submission_text = submission_text


class Attendance:
    """Attendance record model structure"""
    def __init__(self, student_id, student_name, date, status, remarks=None):
        self.student_id = student_id
        self.student_name = student_name
        self.date = date
        self.status = status  # 'present', 'absent', 'late', 'excused'
        self.remarks = remarks
