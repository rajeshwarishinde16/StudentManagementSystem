# 📝 Assignment/Homework Management Feature

## ✅ What's Been Added

Your Student Management System now has a complete **Assignment & Homework Management** module with the following features:

### 🎯 Core Features

1. **Create Assignments**
   - Add assignments with title, description, course, due date, and total marks
   - Assignments are organized by course

2. **Track Submissions**
   - Students can submit assignments with text submissions
   - View all submissions for each assignment
   - Track submission status (Pending, Submitted, Graded)

3. **Grade Assignments**
   - Teachers can grade each submission
   - Assign marks and provide feedback
   - Update grades if needed

4. **View Statistics**
   - See total students, submitted, graded, and pending counts
   - Real-time statistics for each assignment
   - Student-wise submission tracking

---

## 🚀 How to Use

### For Teachers/Admins:

1. **Create an Assignment:**
   - Click "Assignments" in the navigation menu
   - Click "Create New Assignment"
   - Fill in the details and click "Create Assignment"

2. **View Assignment Details:**
   - Click on any assignment card to see details
   - View all submissions and statistics
   - Edit or delete the assignment

3. **Grade Submissions:**
   - Go to assignment details
   - Click "Grade" next to any submission
   - Enter marks and feedback
   - Click "Save Grade"

### For Students:

1. **Submit an Assignment:**
   - Go to "Assignments" page
   - Click on an assignment
   - Click "Submit Assignment"
   - Select your name and enter your submission
   - Click "Submit Assignment"

2. **View Your Submissions:**
   - Go to your student detail page
   - Scroll down to "Assignment Submissions" section
   - See all your submissions and grades

---

## 📂 Files Created/Modified

### New Files:
- `students/models.py` - Assignment and Submission models
- `students/templates/students/assignment_list.html` - List all assignments
- `students/templates/students/assignment_detail.html` - Assignment details & submissions
- `students/templates/students/add_assignment.html` - Create new assignment
- `students/templates/students/edit_assignment.html` - Edit assignment
- `students/templates/students/submit_assignment.html` - Submit assignment form
- `students/templates/students/grade_submission.html` - Grade submission form

### Modified Files:
- `students/mongodb.py` - Added assignment & submission functions
- `students/forms.py` - Added AssignmentForm, SubmissionForm, GradeSubmissionForm
- `students/views.py` - Added 7 new views for assignment management
- `students/urls.py` - Added 7 new URL routes
- `students/templates/students/base.html` - Added "Assignments" link to navigation
- `students/templates/students/student_detail.html` - Added submissions section

---

## 🗄️ MongoDB Collections

Three collections are used:

1. **students** - Student information
2. **assignments** - Assignment details
3. **submissions** - Student submissions

---

## 🎨 Features Highlights

✅ Beautiful, responsive UI with Bootstrap 5  
✅ Real-time statistics and progress tracking  
✅ Color-coded status badges (Pending, Submitted, Graded)  
✅ Feedback system for students  
✅ Easy navigation between students and assignments  
✅ Confirmation modals for delete operations  
✅ Form validation and error handling  

---

## 🔗 URL Routes

| URL | Purpose |
|-----|---------|
| `/assignments/` | List all assignments |
| `/assignments/add/` | Create new assignment |
| `/assignments/<id>/` | View assignment details |
| `/assignments/<id>/edit/` | Edit assignment |
| `/assignments/<id>/delete/` | Delete assignment |
| `/assignments/<id>/submit/` | Submit assignment |
| `/submissions/<id>/grade/` | Grade a submission |

---

## 🎯 Next Steps

Your assignment system is ready to use! Here's what you can do:

1. **Restart your Django server** (if it's not already running):
   ```bash
   py -3.13 manage.py runserver
   ```

2. **Test the features:**
   - Go to http://127.0.0.1:8000/
   - Click "Assignments" in the menu
   - Create a test assignment
   - Submit it as a student
   - Grade the submission

3. **Customize as needed:**
   - Modify templates for your preferred design
   - Add file upload support for submissions
   - Add email notifications
   - Add assignment categories

---

## 💡 Tips

- **Bulk Operations:** You can add multiple assignments for different courses
- **Student Tracking:** Each student's detail page shows their submissions
- **Statistics:** Assignment list shows real-time submission statistics
- **Feedback:** Use the feedback field to provide detailed comments to students

---

## 🐛 Troubleshooting

If you encounter any issues:

1. Make sure MongoDB is running
2. Restart the Django server
3. Clear your browser cache
4. Check the terminal for error messages

---

**Enjoy your new Assignment Management System!** 🎓✨

