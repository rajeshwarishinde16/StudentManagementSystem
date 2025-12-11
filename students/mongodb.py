"""
MongoDB connection and helper functions for Student Management System
"""
from pymongo import MongoClient
from django.conf import settings
from bson.objectid import ObjectId
from datetime import datetime


class MongoDB:
    """MongoDB connection handler"""
    
    _instance = None
    _client = None
    _db = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MongoDB, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        if self._client is None:
            mongo_settings = settings.MONGODB_SETTINGS
            self._client = MongoClient(
                mongo_settings['host'],
                mongo_settings['port']
            )
            self._db = self._client[mongo_settings['database']]
    
    @property
    def db(self):
        return self._db
    
    @property
    def students(self):
        return self._db.students
    
    @property
    def assignments(self):
        return self._db.assignments
    
    @property
    def submissions(self):
        return self._db.submissions
    
    @property
    def user_profiles(self):
        return self._db.user_profiles
    
    @property
    def attendance(self):
        return self._db.attendance


# Helper functions for CRUD operations
def get_all_students():
    """Retrieve all students from MongoDB"""
    mongo = MongoDB()
    students = list(mongo.students.find())
    for student in students:
        student['id'] = str(student['_id'])
        del student['_id']
    return students


def get_student_by_id(student_id):
    """Retrieve a single student by ID"""
    mongo = MongoDB()
    try:
        student = mongo.students.find_one({'_id': ObjectId(student_id)})
        if student:
            student['id'] = str(student['_id'])
            del student['_id']
        return student
    except:
        return None


def create_student(student_data):
    """Create a new student record"""
    mongo = MongoDB()
    student_data['enrollment_date'] = datetime.now()
    result = mongo.students.insert_one(student_data)
    return str(result.inserted_id)


def update_student(student_id, student_data):
    """Update an existing student record"""
    mongo = MongoDB()
    try:
        result = mongo.students.update_one(
            {'_id': ObjectId(student_id)},
            {'$set': student_data}
        )
        return result.modified_count > 0
    except:
        return False


def delete_student(student_id):
    """Delete a student record"""
    mongo = MongoDB()
    try:
        result = mongo.students.delete_one({'_id': ObjectId(student_id)})
        return result.deleted_count > 0
    except:
        return False


def search_students(query):
    """Search students by name, email, or course"""
    mongo = MongoDB()
    students = list(mongo.students.find({
        '$or': [
            {'name': {'$regex': query, '$options': 'i'}},
            {'email': {'$regex': query, '$options': 'i'}},
            {'course': {'$regex': query, '$options': 'i'}}
        ]
    }))
    for student in students:
        student['id'] = str(student['_id'])
        del student['_id']
    return students


# ============================================
# ASSIGNMENT MANAGEMENT FUNCTIONS
# ============================================

def get_all_assignments():
    """Retrieve all assignments from MongoDB"""
    mongo = MongoDB()
    assignments = list(mongo.assignments.find().sort('created_date', -1))
    for assignment in assignments:
        assignment['id'] = str(assignment['_id'])
        del assignment['_id']
    return assignments


def get_assignment_by_id(assignment_id):
    """Retrieve a single assignment by ID"""
    mongo = MongoDB()
    try:
        assignment = mongo.assignments.find_one({'_id': ObjectId(assignment_id)})
        if assignment:
            assignment['id'] = str(assignment['_id'])
            del assignment['_id']
        return assignment
    except:
        return None


def get_assignments_by_course(course):
    """Retrieve all assignments for a specific course"""
    mongo = MongoDB()
    assignments = list(mongo.assignments.find({'course': course}).sort('created_date', -1))
    for assignment in assignments:
        assignment['id'] = str(assignment['_id'])
        del assignment['_id']
    return assignments


def create_assignment(assignment_data):
    """Create a new assignment"""
    mongo = MongoDB()
    assignment_data['created_date'] = datetime.now()
    result = mongo.assignments.insert_one(assignment_data)
    return str(result.inserted_id)


def update_assignment(assignment_id, assignment_data):
    """Update an existing assignment"""
    mongo = MongoDB()
    try:
        result = mongo.assignments.update_one(
            {'_id': ObjectId(assignment_id)},
            {'$set': assignment_data}
        )
        return result.modified_count > 0
    except:
        return False


def delete_assignment(assignment_id):
    """Delete an assignment and all its submissions"""
    mongo = MongoDB()
    try:
        # Delete all submissions for this assignment
        mongo.submissions.delete_many({'assignment_id': assignment_id})
        # Delete the assignment
        result = mongo.assignments.delete_one({'_id': ObjectId(assignment_id)})
        return result.deleted_count > 0
    except:
        return False


# ============================================
# SUBMISSION MANAGEMENT FUNCTIONS
# ============================================

def get_submission(assignment_id, student_id):
    """Get a specific submission"""
    mongo = MongoDB()
    submission = mongo.submissions.find_one({
        'assignment_id': assignment_id,
        'student_id': student_id
    })
    if submission:
        submission['id'] = str(submission['_id'])
        del submission['_id']
    return submission


def get_submissions_by_assignment(assignment_id):
    """Get all submissions for an assignment"""
    mongo = MongoDB()
    submissions = list(mongo.submissions.find({'assignment_id': assignment_id}))
    for submission in submissions:
        submission['id'] = str(submission['_id'])
        del submission['_id']
    return submissions


def get_submissions_by_student(student_id):
    """Get all submissions by a student"""
    mongo = MongoDB()
    submissions = list(mongo.submissions.find({'student_id': student_id}))
    for submission in submissions:
        submission['id'] = str(submission['_id'])
        del submission['_id']
    return submissions


def create_submission(submission_data):
    """Create or update a submission"""
    mongo = MongoDB()
    # Check if submission already exists
    existing = mongo.submissions.find_one({
        'assignment_id': submission_data['assignment_id'],
        'student_id': submission_data['student_id']
    })
    
    if existing:
        # Update existing submission
        result = mongo.submissions.update_one(
            {'_id': existing['_id']},
            {'$set': submission_data}
        )
        return str(existing['_id'])
    else:
        # Create new submission
        submission_data['submission_date'] = datetime.now()
        result = mongo.submissions.insert_one(submission_data)
        return str(result.inserted_id)


def grade_submission(submission_id, marks_obtained, feedback):
    """Grade a submission"""
    mongo = MongoDB()
    try:
        result = mongo.submissions.update_one(
            {'_id': ObjectId(submission_id)},
            {'$set': {
                'marks_obtained': marks_obtained,
                'feedback': feedback,
                'status': 'graded'
            }}
        )
        return result.modified_count > 0
    except:
        return False


def get_assignment_statistics(assignment_id):
    """Get statistics for an assignment"""
    mongo = MongoDB()
    submissions = list(mongo.submissions.find({'assignment_id': assignment_id}))
    
    total_students = mongo.students.count_documents({})
    submitted = len([s for s in submissions if s['status'] in ['submitted', 'graded']])
    graded = len([s for s in submissions if s['status'] == 'graded'])
    pending = total_students - submitted
    
    return {
        'total_students': total_students,
        'submitted': submitted,
        'graded': graded,
        'pending': pending
    }


# ============================================
# USER PROFILE MANAGEMENT FUNCTIONS
# ============================================

def create_user_profile(username, email, role='student', student_id=None):
    """Create a user profile in MongoDB"""
    mongo = MongoDB()
    profile_data = {
        'username': username,
        'email': email,
        'role': role,  # 'admin', 'teacher', 'student'
        'student_id': student_id,  # Link to student record if role is student
        'created_date': datetime.now()
    }
    result = mongo.user_profiles.insert_one(profile_data)
    return str(result.inserted_id)


def get_user_profile(username):
    """Get user profile by username"""
    mongo = MongoDB()
    profile = mongo.user_profiles.find_one({'username': username})
    if profile:
        profile['id'] = str(profile['_id'])
        del profile['_id']
    return profile


def update_user_profile(username, profile_data):
    """Update user profile"""
    mongo = MongoDB()
    try:
        result = mongo.user_profiles.update_one(
            {'username': username},
            {'$set': profile_data}
        )
        return result.modified_count > 0
    except:
        return False


# ============================================
# ATTENDANCE MANAGEMENT FUNCTIONS
# ============================================

def mark_attendance(student_id, student_name, date, status, remarks=None):
    """Mark attendance for a student"""
    mongo = MongoDB()
    attendance_data = {
        'student_id': student_id,
        'student_name': student_name,
        'date': date,
        'status': status,
        'remarks': remarks,
        'created_at': datetime.now()
    }
    
    # Check if attendance already exists for this date
    existing = mongo.attendance.find_one({
        'student_id': student_id,
        'date': date
    })
    
    if existing:
        # Update existing attendance
        result = mongo.attendance.update_one(
            {'_id': existing['_id']},
            {'$set': attendance_data}
        )
        return str(existing['_id'])
    else:
        # Create new attendance record
        result = mongo.attendance.insert_one(attendance_data)
        return str(result.inserted_id)


def get_attendance_by_date(date):
    """Get all attendance records for a specific date"""
    mongo = MongoDB()
    records = list(mongo.attendance.find({'date': date}))
    for record in records:
        record['id'] = str(record['_id'])
        del record['_id']
    return records


def get_attendance_by_student(student_id, start_date=None, end_date=None):
    """Get attendance records for a specific student"""
    mongo = MongoDB()
    query = {'student_id': student_id}
    
    if start_date and end_date:
        query['date'] = {'$gte': start_date, '$lte': end_date}
    
    records = list(mongo.attendance.find(query).sort('date', -1))
    for record in records:
        record['id'] = str(record['_id'])
        del record['_id']
    return records


def get_attendance_statistics(student_id):
    """Get attendance statistics for a student"""
    mongo = MongoDB()
    records = list(mongo.attendance.find({'student_id': student_id}))
    
    total = len(records)
    present = len([r for r in records if r['status'] == 'present'])
    absent = len([r for r in records if r['status'] == 'absent'])
    late = len([r for r in records if r['status'] == 'late'])
    excused = len([r for r in records if r['status'] == 'excused'])
    
    attendance_percentage = (present / total * 100) if total > 0 else 0
    
    return {
        'total': total,
        'present': present,
        'absent': absent,
        'late': late,
        'excused': excused,
        'attendance_percentage': round(attendance_percentage, 2)
    }


# ============================================
# STATISTICS & ANALYTICS FUNCTIONS
# ============================================

def get_dashboard_statistics():
    """Get overall dashboard statistics"""
    mongo = MongoDB()
    
    # Student statistics
    total_students = mongo.students.count_documents({})
    
    # Course distribution
    courses = mongo.students.distinct('course')
    course_distribution = {}
    for course in courses:
        count = mongo.students.count_documents({'course': course})
        course_distribution[course] = count
    
    # Grade distribution
    grades = mongo.students.distinct('grade')
    grade_distribution = {}
    for grade in grades:
        count = mongo.students.count_documents({'grade': grade})
        grade_distribution[grade] = count
    
    # Assignment statistics
    total_assignments = mongo.assignments.count_documents({})
    total_submissions = mongo.submissions.count_documents({})
    graded_submissions = mongo.submissions.count_documents({'status': 'graded'})
    pending_submissions = total_assignments * total_students - total_submissions
    
    # Attendance statistics (today)
    today = datetime.now().strftime('%Y-%m-%d')
    today_attendance = mongo.attendance.count_documents({'date': today})
    today_present = mongo.attendance.count_documents({'date': today, 'status': 'present'})
    today_absent = mongo.attendance.count_documents({'date': today, 'status': 'absent'})
    
    return {
        'total_students': total_students,
        'total_assignments': total_assignments,
        'total_submissions': total_submissions,
        'graded_submissions': graded_submissions,
        'pending_submissions': pending_submissions,
        'course_distribution': course_distribution,
        'grade_distribution': grade_distribution,
        'today_attendance': today_attendance,
        'today_present': today_present,
        'today_absent': today_absent,
        'attendance_percentage': round((today_present / today_attendance * 100) if today_attendance > 0 else 0, 2)
    }


def get_student_performance(student_id):
    """Get detailed performance metrics for a student"""
    mongo = MongoDB()
    
    # Get student info
    student = get_student_by_id(student_id)
    if not student:
        return None
    
    # Get submissions
    submissions = get_submissions_by_student(student_id)
    
    # Calculate performance metrics
    total_assignments = len(submissions)
    graded = len([s for s in submissions if s.get('status') == 'graded'])
    
    if graded > 0:
        total_marks = sum([s.get('marks_obtained', 0) for s in submissions if s.get('status') == 'graded'])
        average_marks = total_marks / graded
    else:
        average_marks = 0
    
    # Get attendance
    attendance_stats = get_attendance_statistics(student_id)
    
    return {
        'student': student,
        'total_assignments': total_assignments,
        'graded_assignments': graded,
        'average_marks': round(average_marks, 2),
        'attendance': attendance_stats
    }


# ============================================
# FILTERING & SORTING FUNCTIONS
# ============================================

def filter_and_sort_students(course=None, grade=None, sort_by='name', sort_order='asc'):
    """Filter and sort students"""
    mongo = MongoDB()
    
    # Build query
    query = {}
    if course:
        query['course'] = course
    if grade:
        query['grade'] = grade
    
    # Build sort
    sort_direction = 1 if sort_order == 'asc' else -1
    
    # Execute query
    students = list(mongo.students.find(query).sort(sort_by, sort_direction))
    
    for student in students:
        student['id'] = str(student['_id'])
        del student['_id']
    
    return students


def get_unique_courses():
    """Get list of unique courses"""
    mongo = MongoDB()
    return sorted(mongo.students.distinct('course'))


def get_unique_grades():
    """Get list of unique grades"""
    mongo = MongoDB()
    return sorted(mongo.students.distinct('grade'))

