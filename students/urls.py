"""
URL configuration for students app
"""
from django.urls import path
from . import views

urlpatterns = [
    # Authentication URLs
    path('register/', views.user_register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.user_profile, name='profile'),
    path('permission-denied/', views.permission_denied, name='permission_denied'),
    
    # Student URLs
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add_student'),
    path('edit/<str:student_id>/', views.edit_student, name='edit_student'),
    path('delete/<str:student_id>/', views.delete_student_view, name='delete_student'),
    path('detail/<str:student_id>/', views.student_detail, name='student_detail'),
    path('student/<str:student_id>/performance/', views.student_performance, name='student_performance'),
    
    # Assignment URLs
    path('assignments/', views.assignment_list, name='assignment_list'),
    path('assignments/add/', views.add_assignment, name='add_assignment'),
    path('assignments/<str:assignment_id>/', views.assignment_detail, name='assignment_detail'),
    path('assignments/<str:assignment_id>/edit/', views.edit_assignment, name='edit_assignment'),
    path('assignments/<str:assignment_id>/delete/', views.delete_assignment_view, name='delete_assignment'),
    path('assignments/<str:assignment_id>/submit/', views.submit_assignment, name='submit_assignment'),
    path('submissions/<str:submission_id>/grade/', views.grade_submission_view, name='grade_submission'),
    
    # Dashboard & Statistics URLs
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Attendance URLs
    path('attendance/', views.attendance_list, name='attendance_list'),
    path('attendance/mark/<str:student_id>/', views.mark_attendance_view, name='mark_attendance'),
    path('attendance/student/<str:student_id>/', views.student_attendance, name='student_attendance'),
    
    # Export URLs
    path('export/students/excel/', views.export_students_excel, name='export_students_excel'),
    path('export/students/pdf/', views.export_students_pdf_view, name='export_students_pdf'),
    path('export/attendance/excel/', views.export_attendance_excel_view, name='export_attendance_excel'),
    path('export/assignments/excel/', views.export_assignments_excel_view, name='export_assignments_excel'),
]

