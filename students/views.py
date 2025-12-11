"""
Views for Student Management System
"""
from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.http import HttpResponse
from .forms import (
    StudentForm, AssignmentForm, SubmissionForm, GradeSubmissionForm, 
    UserRegistrationForm, UserLoginForm, AttendanceForm, FilterForm
)
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .decorators import role_required, admin_required, teacher_or_admin_required, get_user_role
from .mongodb import (
    get_all_students,
    get_student_by_id,
    create_student,
    update_student,
    delete_student,
    search_students,
    # Assignment functions
    get_all_assignments,
    get_assignment_by_id,
    get_assignments_by_course,
    create_assignment,
    update_assignment,
    delete_assignment,
    # Submission functions
    get_submission,
    get_submissions_by_assignment,
    get_submissions_by_student,
    create_submission,
    grade_submission,
    get_assignment_statistics,
    # User profile functions
    create_user_profile,
    get_user_profile,
    update_user_profile,
    # Attendance functions
    mark_attendance,
    get_attendance_by_date,
    get_attendance_by_student,
    get_attendance_statistics,
    # Statistics functions
    get_dashboard_statistics,
    get_student_performance,
    # Filter functions
    filter_and_sort_students,
    get_unique_courses,
    get_unique_grades,
)
from .export_utils import (
    export_students_to_excel,
    export_students_to_pdf,
    export_attendance_to_excel,
    export_assignments_to_excel,
)
from datetime import datetime
import os
from django.conf import settings


@login_required
def home(request):
    """Display all students with filtering and sorting"""
    query = request.GET.get('search', '')
    course_filter = request.GET.get('course', '')
    grade_filter = request.GET.get('grade', '')
    sort_by = request.GET.get('sort_by', 'name')
    sort_order = request.GET.get('sort_order', 'asc')
    
    if query:
        students = search_students(query)
    elif course_filter or grade_filter:
        students = filter_and_sort_students(
            course=course_filter if course_filter else None,
            grade=grade_filter if grade_filter else None,
            sort_by=sort_by,
            sort_order=sort_order
        )
    else:
        students = filter_and_sort_students(sort_by=sort_by, sort_order=sort_order)
    
    # Get user role for template
    user_role = get_user_role(request)
    
    # Get filter options
    courses = get_unique_courses()
    grades = get_unique_grades()
    
    context = {
        'students': students,
        'search_query': query,
        'user_role': user_role,
        'courses': courses,
        'grades': grades,
        'selected_course': course_filter,
        'selected_grade': grade_filter,
        'sort_by': sort_by,
        'sort_order': sort_order,
    }
    return render(request, 'students/home.html', context)


@teacher_or_admin_required
def add_student(request):
    """Add a new student - Admin and Teacher only"""
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            student_data = {
                'name': form.cleaned_data['name'],
                'email': form.cleaned_data['email'],
                'phone': form.cleaned_data['phone'],
                'course': form.cleaned_data['course'],
                'grade': form.cleaned_data['grade'],
            }
            
            # Handle profile picture upload
            if 'profile_picture' in request.FILES:
                profile_pic = request.FILES['profile_picture']
                # Create media directory if it doesn't exist
                media_path = os.path.join(settings.MEDIA_ROOT, 'profile_pictures')
                os.makedirs(media_path, exist_ok=True)
                
                # Save file with unique name
                file_extension = profile_pic.name.split('.')[-1]
                filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{form.cleaned_data['name'].replace(' ', '_')}.{file_extension}"
                file_path = os.path.join(media_path, filename)
                
                with open(file_path, 'wb+') as destination:
                    for chunk in profile_pic.chunks():
                        destination.write(chunk)
                
                student_data['profile_picture'] = f'profile_pictures/{filename}'
            
            student_id = create_student(student_data)
            if student_id:
                messages.success(request, 'Student added successfully!')
                return redirect('home')
            else:
                messages.error(request, 'Failed to add student. Please try again.')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentForm()
    
    return render(request, 'students/add_student.html', {'form': form})


@teacher_or_admin_required
def edit_student(request, student_id):
    """Edit an existing student - Admin and Teacher only"""
    student = get_student_by_id(student_id)
    
    if not student:
        messages.error(request, 'Student not found.')
        return redirect('home')
    
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            student_data = {
                'name': form.cleaned_data['name'],
                'email': form.cleaned_data['email'],
                'phone': form.cleaned_data['phone'],
                'course': form.cleaned_data['course'],
                'grade': form.cleaned_data['grade'],
            }
            
            # Handle profile picture upload
            if 'profile_picture' in request.FILES:
                profile_pic = request.FILES['profile_picture']
                # Create media directory if it doesn't exist
                media_path = os.path.join(settings.MEDIA_ROOT, 'profile_pictures')
                os.makedirs(media_path, exist_ok=True)
                
                # Save file with unique name
                file_extension = profile_pic.name.split('.')[-1]
                filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{form.cleaned_data['name'].replace(' ', '_')}.{file_extension}"
                file_path = os.path.join(media_path, filename)
                
                with open(file_path, 'wb+') as destination:
                    for chunk in profile_pic.chunks():
                        destination.write(chunk)
                
                student_data['profile_picture'] = f'profile_pictures/{filename}'
            
            if update_student(student_id, student_data):
                messages.success(request, 'Student updated successfully!')
                return redirect('home')
            else:
                messages.error(request, 'Failed to update student. Please try again.')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        # Pre-fill the form with existing data
        form = StudentForm(initial={
            'name': student.get('name'),
            'email': student.get('email'),
            'phone': student.get('phone'),
            'course': student.get('course'),
            'grade': student.get('grade'),
        })
    
    context = {
        'form': form,
        'student': student,
        'student_id': student_id
    }
    return render(request, 'students/edit_student.html', context)


@admin_required
@require_http_methods(["POST"])
def delete_student_view(request, student_id):
    """Delete a student - Admin only"""
    if delete_student(student_id):
        messages.success(request, 'Student deleted successfully!')
    else:
        messages.error(request, 'Failed to delete student.')
    
    return redirect('home')


@login_required
def student_detail(request, student_id):
    """View student details - All authenticated users"""
    student = get_student_by_id(student_id)
    
    if not student:
        messages.error(request, 'Student not found.')
        return redirect('home')
    
    # Get student's submissions
    submissions = get_submissions_by_student(student_id)
    
    # Enrich submissions with assignment details
    for submission in submissions:
        assignment = get_assignment_by_id(submission['assignment_id'])
        if assignment:
            submission['assignment_title'] = assignment['title']
            submission['total_marks'] = assignment['total_marks']
    
    context = {
        'student': student,
        'submissions': submissions
    }
    return render(request, 'students/student_detail.html', context)


# ============================================
# ASSIGNMENT VIEWS
# ============================================

@login_required
def assignment_list(request):
    """Display all assignments - All authenticated users"""
    course_filter = request.GET.get('course', '')
    
    if course_filter:
        assignments = get_assignments_by_course(course_filter)
    else:
        assignments = get_all_assignments()
    
    # Add statistics to each assignment
    for assignment in assignments:
        stats = get_assignment_statistics(assignment['id'])
        assignment['stats'] = stats
    
    context = {
        'assignments': assignments,
        'course_filter': course_filter
    }
    return render(request, 'students/assignment_list.html', context)


@login_required
def assignment_detail(request, assignment_id):
    """View assignment details and submissions - All authenticated users"""
    assignment = get_assignment_by_id(assignment_id)
    
    if not assignment:
        messages.error(request, 'Assignment not found.')
        return redirect('assignment_list')
    
    # Get all submissions for this assignment
    submissions = get_submissions_by_assignment(assignment_id)
    
    # Get statistics
    stats = get_assignment_statistics(assignment_id)
    
    context = {
        'assignment': assignment,
        'submissions': submissions,
        'stats': stats
    }
    return render(request, 'students/assignment_detail.html', context)


@teacher_or_admin_required
def add_assignment(request):
    """Add a new assignment - Admin and Teacher only"""
    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            assignment_data = {
                'title': form.cleaned_data['title'],
                'description': form.cleaned_data['description'],
                'course': form.cleaned_data['course'],
                'due_date': form.cleaned_data['due_date'].strftime('%Y-%m-%d'),
                'total_marks': form.cleaned_data['total_marks'],
            }
            assignment_id = create_assignment(assignment_data)
            if assignment_id:
                messages.success(request, 'Assignment created successfully!')
                return redirect('assignment_detail', assignment_id=assignment_id)
            else:
                messages.error(request, 'Failed to create assignment.')
    else:
        form = AssignmentForm()
    
    return render(request, 'students/add_assignment.html', {'form': form})


@teacher_or_admin_required
def edit_assignment(request, assignment_id):
    """Edit an existing assignment - Admin and Teacher only"""
    assignment = get_assignment_by_id(assignment_id)
    
    if not assignment:
        messages.error(request, 'Assignment not found.')
        return redirect('assignment_list')
    
    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            assignment_data = {
                'title': form.cleaned_data['title'],
                'description': form.cleaned_data['description'],
                'course': form.cleaned_data['course'],
                'due_date': form.cleaned_data['due_date'].strftime('%Y-%m-%d'),
                'total_marks': form.cleaned_data['total_marks'],
            }
            if update_assignment(assignment_id, assignment_data):
                messages.success(request, 'Assignment updated successfully!')
                return redirect('assignment_detail', assignment_id=assignment_id)
            else:
                messages.error(request, 'Failed to update assignment.')
    else:
        # Pre-fill the form
        from datetime import datetime
        due_date = datetime.strptime(assignment['due_date'], '%Y-%m-%d').date()
        form = AssignmentForm(initial={
            'title': assignment.get('title'),
            'description': assignment.get('description'),
            'course': assignment.get('course'),
            'due_date': due_date,
            'total_marks': assignment.get('total_marks'),
        })
    
    context = {
        'form': form,
        'assignment': assignment,
        'assignment_id': assignment_id
    }
    return render(request, 'students/edit_assignment.html', context)


@admin_required
@require_http_methods(["POST"])
def delete_assignment_view(request, assignment_id):
    """Delete an assignment - Admin only"""
    if delete_assignment(assignment_id):
        messages.success(request, 'Assignment deleted successfully!')
    else:
        messages.error(request, 'Failed to delete assignment.')
    
    return redirect('assignment_list')


@login_required
def submit_assignment(request, assignment_id):
    """Submit an assignment - All authenticated users"""
    assignment = get_assignment_by_id(assignment_id)
    
    if not assignment:
        messages.error(request, 'Assignment not found.')
        return redirect('assignment_list')
    
    # Get all students for selection
    students = get_all_students()
    
    if request.method == 'POST':
        student_id = request.POST.get('student_id')
        form = SubmissionForm(request.POST)
        
        if form.is_valid() and student_id:
            student = get_student_by_id(student_id)
            if student:
                submission_data = {
                    'assignment_id': assignment_id,
                    'student_id': student_id,
                    'student_name': student['name'],
                    'submission_text': form.cleaned_data['submission_text'],
                    'status': 'submitted'
                }
                submission_id = create_submission(submission_data)
                if submission_id:
                    messages.success(request, 'Assignment submitted successfully!')
                    return redirect('assignment_detail', assignment_id=assignment_id)
                else:
                    messages.error(request, 'Failed to submit assignment.')
        else:
            messages.error(request, 'Please select a student and fill in the submission.')
    else:
        form = SubmissionForm()
    
    context = {
        'assignment': assignment,
        'form': form,
        'students': students
    }
    return render(request, 'students/submit_assignment.html', context)


@teacher_or_admin_required
def grade_submission_view(request, submission_id):
    """Grade a student's submission - Admin and Teacher only"""
    from .mongodb import MongoDB
    mongo = MongoDB()
    
    # Get submission by _id
    from bson.objectid import ObjectId
    submission = mongo.submissions.find_one({'_id': ObjectId(submission_id)})
    
    if not submission:
        messages.error(request, 'Submission not found.')
        return redirect('assignment_list')
    
    # Convert _id to id
    submission['id'] = str(submission['_id'])
    
    # Get assignment details
    assignment = get_assignment_by_id(submission['assignment_id'])
    
    if request.method == 'POST':
        form = GradeSubmissionForm(request.POST)
        if form.is_valid():
            marks = form.cleaned_data['marks_obtained']
            feedback = form.cleaned_data['feedback']
            
            # Validate marks don't exceed total
            if marks > assignment['total_marks']:
                messages.error(request, f'Marks cannot exceed {assignment["total_marks"]}')
            else:
                if grade_submission(submission_id, marks, feedback):
                    messages.success(request, 'Submission graded successfully!')
                    return redirect('assignment_detail', assignment_id=submission['assignment_id'])
                else:
                    messages.error(request, 'Failed to grade submission.')
    else:
        # Pre-fill if already graded
        initial_data = {}
        if submission.get('marks_obtained') is not None:
            initial_data['marks_obtained'] = submission['marks_obtained']
            initial_data['feedback'] = submission.get('feedback', '')
        form = GradeSubmissionForm(initial=initial_data)
    
    context = {
        'form': form,
        'submission': submission,
        'assignment': assignment
    }
    return render(request, 'students/grade_submission.html', context)


# ============================================
# AUTHENTICATION VIEWS
# ============================================

def user_register(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            role = form.cleaned_data['role']
            
            # Check if username already exists
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists!')
            else:
                # Create Django user
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password
                )
                
                # Create MongoDB profile
                create_user_profile(username, email, role)
                
                messages.success(request, 'Registration successful! Please login.')
                return redirect('login')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'students/register.html', {'form': form})


def user_login(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                
                # Redirect to next page if specified
                next_page = request.GET.get('next', 'home')
                return redirect(next_page)
            else:
                messages.error(request, 'Invalid username or password!')
    else:
        form = UserLoginForm()
    
    return render(request, 'students/login.html', {'form': form})


def user_logout(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully!')
    return redirect('login')


@login_required
def user_profile(request):
    """User profile view"""
    profile = get_user_profile(request.user.username)
    
    context = {
        'user': request.user,
        'profile': profile
    }
    return render(request, 'students/profile.html', context)


@login_required
def permission_denied(request):
    """Permission denied page"""
    profile = get_user_profile(request.user.username)
    user_role = profile.get('role') if profile else 'unknown'
    
    context = {
        'user_role': user_role
    }
    return render(request, 'students/permission_denied.html', context)


# ============================================
# STATISTICS & DASHBOARD VIEWS
# ============================================

@login_required
def dashboard(request):
    """Statistics dashboard view"""
    stats = get_dashboard_statistics()
    user_role = get_user_role(request)
    
    context = {
        'stats': stats,
        'user_role': user_role
    }
    return render(request, 'students/dashboard.html', context)


@login_required
def student_performance(request, student_id):
    """Student performance view"""
    performance = get_student_performance(student_id)
    
    if not performance:
        messages.error(request, 'Student not found.')
        return redirect('home')
    
    user_role = get_user_role(request)
    
    context = {
        'performance': performance,
        'user_role': user_role
    }
    return render(request, 'students/student_performance.html', context)


# ============================================
# ATTENDANCE VIEWS
# ============================================

@teacher_or_admin_required
def attendance_list(request):
    """View attendance list"""
    selected_date = request.GET.get('date', datetime.now().strftime('%Y-%m-%d'))
    records = get_attendance_by_date(selected_date)
    
    # Get all students to show who hasn't been marked
    all_students = get_all_students()
    marked_student_ids = [r['student_id'] for r in records]
    unmarked_students = [s for s in all_students if s['id'] not in marked_student_ids]
    
    user_role = get_user_role(request)
    
    context = {
        'records': records,
        'unmarked_students': unmarked_students,
        'selected_date': selected_date,
        'user_role': user_role
    }
    return render(request, 'students/attendance_list.html', context)


@teacher_or_admin_required
def mark_attendance_view(request, student_id):
    """Mark attendance for a student"""
    student = get_student_by_id(student_id)
    
    if not student:
        messages.error(request, 'Student not found.')
        return redirect('attendance_list')
    
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            date = form.cleaned_data['date'].strftime('%Y-%m-%d')
            status = form.cleaned_data['status']
            remarks = form.cleaned_data['remarks']
            
            mark_attendance(
                student_id=student_id,
                student_name=student['name'],
                date=date,
                status=status,
                remarks=remarks
            )
            
            messages.success(request, f'Attendance marked for {student["name"]}!')
            return redirect('attendance_list')
    else:
        form = AttendanceForm()
    
    context = {
        'form': form,
        'student': student
    }
    return render(request, 'students/mark_attendance.html', context)


@login_required
def student_attendance(request, student_id):
    """View attendance for a specific student"""
    student = get_student_by_id(student_id)
    
    if not student:
        messages.error(request, 'Student not found.')
        return redirect('home')
    
    records = get_attendance_by_student(student_id)
    stats = get_attendance_statistics(student_id)
    user_role = get_user_role(request)
    
    context = {
        'student': student,
        'records': records,
        'stats': stats,
        'user_role': user_role
    }
    return render(request, 'students/student_attendance.html', context)


# ============================================
# EXPORT VIEWS
# ============================================

@login_required
def export_students_excel(request):
    """Export students to Excel"""
    students = get_all_students()
    output = export_students_to_excel(students)
    
    response = HttpResponse(
        output.read(),
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=students_{datetime.now().strftime("%Y%m%d")}.xlsx'
    return response


@login_required
def export_students_pdf_view(request):
    """Export students to PDF"""
    students = get_all_students()
    output = export_students_to_pdf(students)
    
    response = HttpResponse(output.read(), content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename=students_{datetime.now().strftime("%Y%m%d")}.pdf'
    return response


@teacher_or_admin_required
def export_attendance_excel_view(request):
    """Export attendance to Excel"""
    selected_date = request.GET.get('date', datetime.now().strftime('%Y-%m-%d'))
    records = get_attendance_by_date(selected_date)
    
    output = export_attendance_to_excel(records, f"Attendance Report - {selected_date}")
    
    response = HttpResponse(
        output.read(),
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=attendance_{selected_date}.xlsx'
    return response


@teacher_or_admin_required
def export_assignments_excel_view(request):
    """Export assignments to Excel"""
    assignments = get_all_assignments()
    output = export_assignments_to_excel(assignments)
    
    response = HttpResponse(
        output.read(),
        content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
    )
    response['Content-Disposition'] = f'attachment; filename=assignments_{datetime.now().strftime("%Y%m%d")}.xlsx'
    return response

