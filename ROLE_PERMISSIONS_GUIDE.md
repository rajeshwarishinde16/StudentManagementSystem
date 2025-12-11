# 🔐 Role-Based Permissions Guide

## ✅ Complete Permission System Implemented!

Your Student Management System now has **full role-based access control** with different permissions for each user role!

---

## 👥 User Roles & Permissions

### 🔴 **Administrator** (Full Access)

#### ✅ Can Do Everything:
- ✅ **Students**: View, Add, Edit, Delete
- ✅ **Assignments**: View, Create, Edit, Delete
- ✅ **Submissions**: View, Grade
- ✅ **All Features**: Full system access

#### 🎯 Use Case:
- System administrators
- School principals
- IT staff

---

### 🟢 **Teacher** (Teaching & Grading)

#### ✅ Allowed:
- ✅ **Students**: View, Add, Edit
- ✅ **Assignments**: View, Create, Edit
- ✅ **Submissions**: View, Grade
- ✅ **Statistics**: View all stats

#### ❌ Not Allowed:
- ❌ **Students**: Delete
- ❌ **Assignments**: Delete

#### 🎯 Use Case:
- Course instructors
- Teaching assistants
- Faculty members

---

### 🔵 **Student** (Learning & Submission)

#### ✅ Allowed:
- ✅ **Students**: View list and details
- ✅ **Assignments**: View all assignments
- ✅ **Submissions**: Submit own work
- ✅ **Grades**: View own grades and feedback

#### ❌ Not Allowed:
- ❌ **Students**: Add, Edit, Delete
- ❌ **Assignments**: Create, Edit, Delete
- ❌ **Submissions**: Grade or view others' work

#### 🎯 Use Case:
- Enrolled students
- Learners

---

## 🛡️ Permission Matrix

| Feature | Admin | Teacher | Student |
|---------|-------|---------|---------|
| **View Students** | ✅ | ✅ | ✅ |
| **Add Students** | ✅ | ✅ | ❌ |
| **Edit Students** | ✅ | ✅ | ❌ |
| **Delete Students** | ✅ | ❌ | ❌ |
| **View Assignments** | ✅ | ✅ | ✅ |
| **Create Assignments** | ✅ | ✅ | ❌ |
| **Edit Assignments** | ✅ | ✅ | ❌ |
| **Delete Assignments** | ✅ | ❌ | ❌ |
| **Submit Assignments** | ✅ | ✅ | ✅ |
| **Grade Submissions** | ✅ | ✅ | ❌ |
| **View All Submissions** | ✅ | ✅ | ❌ |
| **View Own Submissions** | ✅ | ✅ | ✅ |

---

## 🔒 Security Features

### 1. **Decorator-Based Protection**
Every view is protected with role-specific decorators:
```python
@admin_required                    # Admin only
@teacher_or_admin_required        # Teacher or Admin
@login_required                   # Any authenticated user
```

### 2. **Template-Level Hiding**
Buttons and links are hidden based on role:
```django
{% if is_admin %}
    <!-- Admin-only content -->
{% endif %}

{% if is_admin or is_teacher %}
    <!-- Teacher and Admin content -->
{% endif %}
```

### 3. **Context Processor**
User role is automatically available in all templates:
- `user_role` - Current user's role
- `is_admin` - Boolean for admin check
- `is_teacher` - Boolean for teacher check
- `is_student` - Boolean for student check

### 4. **Permission Denied Page**
Users see a friendly error page when accessing restricted features.

---

## 📂 Files Created/Modified

### New Files:
- `students/decorators.py` - Permission decorators
- `students/context_processors.py` - Role context for templates
- `students/templates/students/permission_denied.html` - Access denied page
- `ROLE_PERMISSIONS_GUIDE.md` - This guide

### Modified Files:
- `student_management/settings.py` - Added context processor
- `students/views.py` - Added decorators to all views
- `students/urls.py` - Added permission_denied route
- `students/templates/students/home.html` - Role-based buttons
- `students/templates/students/assignment_list.html` - Role-based actions
- `students/templates/students/assignment_detail.html` - Role-based features
- `students/templates/students/student_detail.html` - Role-based actions

---

## 🚀 How It Works

### 1. **User Logs In**
- Django authenticates the user
- User profile is fetched from MongoDB
- Role is stored in the session

### 2. **User Accesses a Page**
- Decorator checks user's role
- If authorized → Page loads
- If not authorized → Redirected to "Permission Denied"

### 3. **Template Renders**
- Context processor adds role variables
- Templates show/hide features based on role
- Users only see what they can access

---

## 🎯 Testing Different Roles

### Create Test Accounts:

1. **Admin Account:**
   ```
   Username: admin
   Email: admin@example.com
   Password: admin123
   Role: Administrator
   ```

2. **Teacher Account:**
   ```
   Username: teacher1
   Email: teacher@example.com
   Password: teacher123
   Role: Teacher
   ```

3. **Student Account:**
   ```
   Username: student1
   Email: student@example.com
   Password: student123
   Role: Student
   ```

### Test Scenarios:

#### As Admin:
1. ✅ Add a new student
2. ✅ Edit student details
3. ✅ Delete a student
4. ✅ Create an assignment
5. ✅ Delete an assignment
6. ✅ Grade submissions

#### As Teacher:
1. ✅ Add a new student
2. ✅ Edit student details
3. ❌ Try to delete a student (should see "Permission Denied")
4. ✅ Create an assignment
5. ❌ Try to delete an assignment (should see "Permission Denied")
6. ✅ Grade submissions

#### As Student:
1. ❌ Try to add a student (button hidden, URL blocked)
2. ❌ Try to edit a student (button hidden, URL blocked)
3. ✅ View assignments
4. ✅ Submit an assignment
5. ✅ View own grades
6. ❌ Try to grade submissions (button hidden, URL blocked)

---

## 🔧 Permission Decorators

### Available Decorators:

```python
from students.decorators import (
    admin_required,              # Admin only
    teacher_or_admin_required,   # Teacher or Admin
    role_required,               # Custom roles
    get_user_role,               # Get current user's role
    has_permission               # Check if user has permission
)
```

### Usage Examples:

```python
# Admin only
@admin_required
def delete_student(request, student_id):
    # Only admins can access this
    pass

# Teacher or Admin
@teacher_or_admin_required
def create_assignment(request):
    # Teachers and admins can access this
    pass

# Custom roles
@role_required('admin', 'teacher', 'student')
def view_dashboard(request):
    # All authenticated users can access this
    pass
```

---

## 🎨 Template Variables

### Available in All Templates:

```django
{{ user_role }}     <!-- 'admin', 'teacher', or 'student' -->
{{ is_admin }}      <!-- True/False -->
{{ is_teacher }}    <!-- True/False -->
{{ is_student }}    <!-- True/False -->
```

### Usage Examples:

```django
<!-- Show for admins only -->
{% if is_admin %}
    <button>Delete</button>
{% endif %}

<!-- Show for teachers and admins -->
{% if is_admin or is_teacher %}
    <button>Edit</button>
{% endif %}

<!-- Show different content based on role -->
{% if is_student %}
    <p>Submit your assignment</p>
{% elif is_teacher %}
    <p>Grade submissions</p>
{% else %}
    <p>Manage system</p>
{% endif %}
```

---

## 🐛 Troubleshooting

### "Permission Denied" Error:
- **Cause**: Your role doesn't have access to this feature
- **Solution**: Login with an account that has the required role

### Can't see Edit/Delete buttons:
- **Cause**: Your role doesn't have permission
- **Solution**: This is expected behavior for security

### Role not showing correctly:
- **Cause**: User profile might not be created
- **Solution**: Logout and login again, or contact administrator

---

## 💡 Best Practices

### For Administrators:
1. Create separate accounts for each role
2. Don't share admin credentials
3. Regularly review user permissions
4. Monitor system access logs

### For Teachers:
1. Only edit students in your courses
2. Grade submissions promptly
3. Provide detailed feedback
4. Don't attempt to access admin features

### For Students:
1. Only access your own submissions
2. Don't try to access restricted features
3. Submit assignments on time
4. Check your grades regularly

---

## 🔐 Security Notes

1. **Password Security**: All passwords are hashed using Django's secure hashing
2. **Session Management**: Sessions expire after inactivity
3. **CSRF Protection**: All forms protected against CSRF attacks
4. **Role Verification**: Every request checks user permissions
5. **URL Protection**: Direct URL access is blocked for unauthorized users

---

## 📊 Permission Flow

```
User Login
    ↓
Authenticate
    ↓
Fetch User Profile (MongoDB)
    ↓
Store Role in Session
    ↓
User Accesses Feature
    ↓
Check Permission (Decorator)
    ↓
    ├─ Authorized → Load Page
    └─ Not Authorized → Permission Denied
```

---

## 🎓 Summary

✅ **3 User Roles** with distinct permissions  
✅ **Decorator-Based** view protection  
✅ **Template-Level** feature hiding  
✅ **Context Processor** for role variables  
✅ **Permission Denied** page for unauthorized access  
✅ **Secure** by default  
✅ **Easy to extend** with new roles  

---

**Your Student Management System now has enterprise-level role-based access control!** 🔐✨

Test it out by creating accounts with different roles and exploring the system!

