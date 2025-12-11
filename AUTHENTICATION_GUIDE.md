# 🔐 Authentication System Guide

## ✅ What's Been Added

Your Student Management System now has a complete **User Authentication & Authorization** system with role-based access control!

### 🎯 Features Implemented:

1. **User Registration**
   - Create new accounts with username, email, and password
   - Choose role: Admin, Teacher, or Student
   - Password confirmation validation
   - Duplicate username prevention

2. **User Login/Logout**
   - Secure login with username and password
   - Session management
   - Automatic redirect to dashboard
   - Welcome messages

3. **User Profiles**
   - View account information
   - See assigned role
   - Role-based feature descriptions

4. **Role-Based Access**
   - **Admin**: Full access to all features
   - **Teacher**: Create assignments, grade submissions, view students
   - **Student**: View assignments, submit work, track grades

5. **Protected Routes**
   - Login required for accessing system features
   - Automatic redirect to login page
   - Return to intended page after login

---

## 🚀 How to Use

### 1. **Register a New Account**

Visit: `http://127.0.0.1:8000/register/`

- Enter your username (unique)
- Provide email address
- Create a strong password
- Confirm password
- Select your role (Admin, Teacher, or Student)
- Click "Create Account"

### 2. **Login to Your Account**

Visit: `http://127.0.0.1:8000/login/`

- Enter your username
- Enter your password
- Click "Login"
- You'll be redirected to the dashboard

### 3. **View Your Profile**

- Click on your username in the navigation bar
- Select "My Profile"
- View your account details and role

### 4. **Logout**

- Click on your username in the navigation bar
- Select "Logout"
- You'll be logged out and redirected to login page

---

## 👥 User Roles & Permissions

### 🔴 **Administrator**
**Full System Access**
- ✅ Manage all students
- ✅ Create, edit, delete assignments
- ✅ Grade all submissions
- ✅ View all statistics
- ✅ Access all features

### 🟢 **Teacher**
**Teaching & Grading**
- ✅ View student information
- ✅ Create and manage assignments
- ✅ Grade student submissions
- ✅ Provide feedback
- ✅ View assignment statistics

### 🔵 **Student**
**Learning & Submission**
- ✅ View assignments
- ✅ Submit assignments
- ✅ View own grades and feedback
- ✅ Track submission history
- ❌ Cannot create/edit assignments
- ❌ Cannot grade submissions

---

## 📂 Files Created/Modified

### New Files:
- `students/templates/students/login.html` - Login page
- `students/templates/students/register.html` - Registration page
- `students/templates/students/profile.html` - User profile page
- `AUTHENTICATION_GUIDE.md` - This guide

### Modified Files:
- `student_management/settings.py` - Added authentication settings
- `students/mongodb.py` - Added user profile functions
- `students/forms.py` - Added UserRegistrationForm, UserLoginForm
- `students/views.py` - Added authentication views
- `students/urls.py` - Added authentication URLs
- `students/templates/students/base.html` - Updated navigation with login/logout

---

## 🗄️ Database Collections

### Django SQLite (db.sqlite3):
- **auth_user** - Django user accounts (username, password, email)
- **django_session** - User sessions

### MongoDB:
- **user_profiles** - Extended user information (role, student_id, created_date)
- **students** - Student records
- **assignments** - Assignment details
- **submissions** - Student submissions

---

## 🔒 Security Features

✅ **Password Hashing** - Passwords are securely hashed using Django's built-in system  
✅ **CSRF Protection** - All forms protected against CSRF attacks  
✅ **Session Management** - Secure session handling  
✅ **Login Required** - Protected routes require authentication  
✅ **Password Confirmation** - Prevents typos during registration  
✅ **Unique Usernames** - Prevents duplicate accounts  

---

## 🎨 UI Features

- **Beautiful Login Page** - Gradient design with icons
- **Registration Form** - Clean, user-friendly interface
- **User Dropdown** - Quick access to profile and logout
- **Responsive Design** - Works on all devices
- **Success Messages** - Visual feedback for all actions
- **Error Handling** - Clear error messages

---

## 🔗 URL Routes

| URL | Purpose | Access |
|-----|---------|--------|
| `/register/` | User registration | Public |
| `/login/` | User login | Public |
| `/logout/` | User logout | Authenticated |
| `/profile/` | User profile | Authenticated |
| `/` | Home/Dashboard | Authenticated |
| `/add/` | Add student | Authenticated |
| `/assignments/` | View assignments | Authenticated |

---

## 🎯 Quick Start

### Create Your First Admin Account:

1. **Start the server** (if not running):
   ```bash
   py -3.13 manage.py runserver
   ```

2. **Visit registration page**:
   ```
   http://127.0.0.1:8000/register/
   ```

3. **Fill in the form**:
   - Username: `admin`
   - Email: `admin@example.com`
   - Password: `admin123` (or your choice)
   - Confirm Password: `admin123`
   - Role: `Administrator`

4. **Click "Create Account"**

5. **Login** with your credentials

6. **Start using the system!**

---

## 💡 Tips & Best Practices

### For Administrators:
- Create teacher accounts for instructors
- Create student accounts linked to student records
- Monitor system usage and activities

### For Teachers:
- Create assignments for your courses
- Grade submissions promptly
- Provide detailed feedback to students

### For Students:
- Submit assignments before due dates
- Check your grades regularly
- Read teacher feedback carefully

---

## 🔧 Customization Options

Want to enhance the authentication system? Here are some ideas:

1. **Email Verification**
   - Send verification emails on registration
   - Confirm email before allowing login

2. **Password Reset**
   - "Forgot Password" functionality
   - Email-based password reset

3. **Two-Factor Authentication (2FA)**
   - Add extra security layer
   - SMS or app-based verification

4. **Social Login**
   - Login with Google, Facebook, etc.
   - OAuth integration

5. **Profile Pictures**
   - Upload and display user avatars
   - Personalize profiles

6. **Activity Logs**
   - Track user actions
   - View login history

---

## 🐛 Troubleshooting

### "Username already exists" error:
- Choose a different username
- Usernames must be unique

### Can't login after registration:
- Check username and password
- Ensure Caps Lock is off
- Passwords are case-sensitive

### Redirected to login page:
- You need to be logged in to access that page
- Login and try again

### Forgot password:
- Currently, contact an administrator
- (Password reset feature can be added)

---

## 📊 Default Test Accounts

You can create these accounts for testing:

| Username | Role | Purpose |
|----------|------|---------|
| `admin` | Administrator | Full system access |
| `teacher1` | Teacher | Create and grade assignments |
| `student1` | Student | Submit and view assignments |

---

## 🎓 Next Steps

Your authentication system is complete! Here's what you can do next:

1. ✅ **Create user accounts** for all users
2. ✅ **Test different roles** to see permissions
3. ✅ **Link student accounts** to student records
4. ✅ **Customize** the authentication flow
5. ✅ **Add more features** like password reset

---

**Your Student Management System is now secure with user authentication!** 🔐✨

For questions or issues, refer to this guide or check the code comments.

