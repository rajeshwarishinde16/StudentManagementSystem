# STUDENT MANAGEMENT SYSTEM
## Complete Project Documentation - Part 2

---

## 3. ANALYSIS AND DESIGN

### 3.1 Class Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLASS DIAGRAM                             │
│                 Student Management System                        │
└─────────────────────────────────────────────────────────────────┘

┌──────────────────────┐
│      User            │
├──────────────────────┤
│ - id: ObjectId       │
│ - username: String   │
│ - email: String      │
│ - password: String   │
│ - is_active: Boolean │
│ - date_joined: Date  │
├──────────────────────┤
│ + register()         │
│ + login()            │
│ + logout()           │
│ + change_password()  │
└──────────────────────┘
         △
         │
         │ inherits
         │
┌────────┴─────────────────────────────────────┐
│                                               │
┌──────────────────┐  ┌──────────────────┐  ┌──────────────────┐
│  Administrator   │  │     Teacher      │  │     Student      │
├──────────────────┤  ├──────────────────┤  ├──────────────────┤
│ - role: String   │  │ - role: String   │  │ - role: String   │
│ - permissions[]  │  │ - subjects[]     │  │ - student_id: ID │
├──────────────────┤  ├──────────────────┤  ├──────────────────┤
│ + manage_users() │  │ + create_assign()│  │ + submit_work()  │
│ + delete_data()  │  │ + mark_attend()  │  │ + view_grades()  │
│ + view_reports() │  │ + grade_work()   │  │ + check_attend() │
└──────────────────┘  └──────────────────┘  └──────────────────┘


┌──────────────────────────────┐
│        Student               │
├──────────────────────────────┤
│ - id: ObjectId               │
│ - name: String               │
│ - email: String              │
│ - phone: String              │
│ - course: String             │
│ - grade: String              │
│ - profile_picture: String    │
│ - enrollment_date: Date      │
├──────────────────────────────┤
│ + create()                   │
│ + read()                     │
│ + update()                   │
│ + delete()                   │
│ + search()                   │
│ + filter()                   │
└──────────────────────────────┘
         △
         │ has
         │
┌────────┴──────────────────────────────────────┐
│                                                │
┌──────────────────┐  ┌──────────────────────┐  ┌──────────────────┐
│   Attendance     │  │    Assignment        │  │   Submission     │
├──────────────────┤  ├──────────────────────┤  ├──────────────────┤
│ - id: ObjectId   │  │ - id: ObjectId       │  │ - id: ObjectId   │
│ - student_id: ID │  │ - title: String      │  │ - assignment_id  │
│ - student_name   │  │ - description: Text  │  │ - student_id: ID │
│ - date: Date     │  │ - course: String     │  │ - student_name   │
│ - status: String │  │ - due_date: Date     │  │ - submission_text│
│ - remarks: Text  │  │ - total_marks: Int   │  │ - submitted_at   │
│ - created_at     │  │ - created_date: Date │  │ - marks_obtained │
├──────────────────┤  ├──────────────────────┤  │ - feedback: Text │
│ + mark()         │  │ + create()           │  │ - status: String │
│ + get_by_date()  │  │ + update()           │  ├──────────────────┤
│ + get_by_student│  │ + delete()           │  │ + submit()       │
│ + calculate_stat│  │ + get_by_course()    │  │ + grade()        │
└──────────────────┘  └──────────────────────┘  │ + get_by_assign()│
                                                 └──────────────────┘


┌──────────────────────────────┐
│      UserProfile             │
├──────────────────────────────┤
│ - id: ObjectId               │
│ - username: String           │
│ - email: String              │
│ - role: String               │
│ - student_id: ObjectId       │
│ - created_date: Date         │
├──────────────────────────────┤
│ + create_profile()           │
│ + get_profile()              │
│ + update_profile()           │
│ + check_permission()         │
└──────────────────────────────┘


┌──────────────────────────────┐
│      ExportUtility           │
├──────────────────────────────┤
│ - format: String             │
│ - data: Array                │
│ - filename: String           │
├──────────────────────────────┤
│ + export_to_excel()          │
│ + export_to_pdf()            │
│ + format_data()              │
│ + generate_file()            │
└──────────────────────────────┘
```

#### Class Relationships:
- **User** ←→ **UserProfile** (One-to-One)
- **Student** ←→ **Attendance** (One-to-Many)
- **Student** ←→ **Submission** (One-to-Many)
- **Assignment** ←→ **Submission** (One-to-Many)
- **Teacher** ←→ **Assignment** (One-to-Many)

---

### 3.2 Data Flow Diagram

#### 3.2.1 Level 0 DFD (Context Diagram)

```
                    ┌─────────────────────┐
                    │   Administrator     │
                    └──────────┬──────────┘
                               │
                               │ Manages System
                               │ Views Reports
                               ↓
    ┌──────────────┐    ┌─────────────────────┐    ┌──────────────┐
    │   Teacher    │───→│   Student           │←───│   Student    │
    │              │    │   Management        │    │              │
    │              │    │   System            │    │              │
    └──────────────┘    └─────────────────────┘    └──────────────┘
           │                      ↕                        │
           │                      │                        │
           │              ┌───────┴────────┐              │
           │              │   MongoDB      │              │
           │              │   Database     │              │
           │              └────────────────┘              │
           │                                              │
           └─ Creates Assignments                         │
           └─ Marks Attendance                            │
           └─ Grades Submissions                          │
                                                          │
                                              Submits Work ─┘
                                              Views Grades
                                              Checks Attendance
```

#### 3.2.2 Level 1 DFD (Main Processes)

```
┌──────────────┐
│   User       │
└──────┬───────┘
       │
       │ Login Credentials
       ↓
┌─────────────────────────────────────────────────────────────────┐
│  1.0 Authentication & Authorization                              │
│  - Validate credentials                                          │
│  - Check user role                                               │
│  - Create session                                                │
└──────────────────────┬──────────────────────────────────────────┘
                       │ User Data
                       ↓
              ┌────────────────┐
              │  User_Profiles │
              │  Collection    │
              └────────────────┘
                       │
       ┌───────────────┼───────────────┐
       │               │               │
       ↓               ↓               ↓
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│ 2.0 Student │ │ 3.0 Attend- │ │ 4.0 Assign- │
│ Management  │ │ ance Mgmt   │ │ ment Mgmt   │
└─────────────┘ └─────────────┘ └─────────────┘
       │               │               │
       ↓               ↓               ↓
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│  Students   │ │ Attendance  │ │ Assignments │
│ Collection  │ │ Collection  │ │ Collection  │
└─────────────┘ └─────────────┘ └─────────────┘
       │                              │
       │                              ↓
       │                       ┌─────────────┐
       │                       │ Submissions │
       │                       │ Collection  │
       │                       └─────────────┘
       │
       ↓
┌─────────────────────────────────────────────┐
│  5.0 Analytics & Reporting                  │
│  - Generate statistics                      │
│  - Create charts                            │
│  - Export data                              │
└─────────────────────────────────────────────┘
       │
       ↓
┌─────────────┐
│   Reports   │
│  (Excel/PDF)│
└─────────────┘
```

#### 3.2.3 Level 2 DFD (Student Management Process)

```
┌──────────────┐
│ Teacher/Admin│
└──────┬───────┘
       │
       │ Student Data
       ↓
┌──────────────────────────────────────────────┐
│  2.1 Validate Input                          │
│  - Check required fields                     │
│  - Validate email format                     │
│  - Validate phone number                     │
└──────────────────┬───────────────────────────┘
                   │ Validated Data
                   ↓
┌──────────────────────────────────────────────┐
│  2.2 Process Profile Picture                 │
│  - Validate image format                     │
│  - Save to media folder                      │
│  - Generate filename                         │
└──────────────────┬───────────────────────────┘
                   │ Complete Data
                   ↓
┌──────────────────────────────────────────────┐
│  2.3 Database Operation                      │
│  - Insert/Update/Delete                      │
│  - Add timestamp                             │
│  - Return result                             │
└──────────────────┬───────────────────────────┘
                   │
                   ↓
              ┌─────────────┐
              │  Students   │
              │  Collection │
              └─────────────┘
                   │
                   ↓
┌──────────────────────────────────────────────┐
│  2.4 Display Result                          │
│  - Show success/error message                │
│  - Redirect to list                          │
└──────────────────────────────────────────────┘
```

---

### 3.3 Use Case Diagram

```
                    STUDENT MANAGEMENT SYSTEM
                         USE CASE DIAGRAM

┌────────────────────────────────────────────────────────────────────┐
│                                                                    │
│   ┌──────────────┐                                                │
│   │Administrator │                                                │
│   └──────┬───────┘                                                │
│          │                                                         │
│          │────────→ (Manage Users)                                │
│          │                                                         │
│          │────────→ (Add Student)                                 │
│          │                                                         │
│          │────────→ (Edit Student)                                │
│          │                                                         │
│          │────────→ (Delete Student)                              │
│          │                                                         │
│          │────────→ (View Dashboard)                              │
│          │                                                         │
│          │────────→ (Export Data)                                 │
│          │                                                         │
│          │────────→ (Manage Assignments)                          │
│          │                                                         │
│          │────────→ (Mark Attendance)                             │
│          │                                                         │
│          │────────→ (View Reports)                                │
│                                                                    │
│   ┌──────────────┐                                                │
│   │   Teacher    │                                                │
│   └──────┬───────┘                                                │
│          │                                                         │
│          │────────→ (Add Student)                                 │
│          │                                                         │
│          │────────→ (Edit Student)                                │
│          │                                                         │
│          │────────→ (Create Assignment) ←──── «extends» ─────┐   │
│          │                                    (Set Due Date)   │   │
│          │                                    (Assign Marks)   │   │
│          │                                                     │   │
│          │────────→ (Mark Attendance) ←──── «extends» ────────┤   │
│          │                              (Add Remarks)          │   │
│          │                              (Select Status)        │   │
│          │                                                     │   │
│          │────────→ (Grade Submission) ←──── «extends» ───────┤   │
│          │                              (Provide Feedback)     │   │
│          │                              (Assign Marks)         │   │
│          │                                                     │   │
│          │────────→ (View Dashboard)                          │   │
│          │                                                     │   │
│          │────────→ (Export Data)                             │   │
│                                                                │   │
│   ┌──────────────┐                                            │   │
│   │   Student    │                                            │   │
│   └──────┬───────┘                                            │   │
│          │                                                     │   │
│          │────────→ (View Student List)                       │   │
│          │                                                     │   │
│          │────────→ (View Assignments)                        │   │
│          │                                                     │   │
│          │────────→ (Submit Assignment) ←──── «extends» ──────┤   │
│          │                               (Upload File)        │   │
│          │                               (Add Text)           │   │
│          │                                                     │   │
│          │────────→ (View Own Attendance)                     │   │
│          │                                                     │   │
│          │────────→ (View Own Grades)                         │   │
│          │                                                     │   │
│          │────────→ (View Dashboard)                          │   │
│                                                                    │
│                                                                    │
│   ┌──────────────┐                                                │
│   │   System     │                                                │
│   └──────┬───────┘                                                │
│          │                                                         │
│          │────────→ (Authenticate User) ←──── «includes» ─────┐   │
│          │                                (Validate Credentials)   │
│          │                                (Create Session)         │
│          │                                                         │
│          │────────→ (Calculate Statistics)                        │
│          │                                                         │
│          │────────→ (Generate Charts)                             │
│          │                                                         │
│          │────────→ (Send Notifications)                          │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘

Legend:
───────→  Association
«extends»  Extension relationship
«includes» Inclusion relationship
```

---

### 3.4 Sequence Diagram

#### 3.4.1 User Login Sequence

```
User          Browser        Django View      MongoDB        Session
 │               │                │              │              │
 │  Enter URL    │                │              │              │
 ├──────────────→│                │              │              │
 │               │  GET /login/   │              │              │
 │               ├───────────────→│              │              │
 │               │                │              │              │
 │               │  Login Form    │              │              │
 │               │←───────────────┤              │              │
 │  Display Form │                │              │              │
 │←──────────────┤                │              │              │
 │               │                │              │              │
 │ Submit Form   │                │              │              │
 ├──────────────→│                │              │              │
 │               │ POST /login/   │              │              │
 │               ├───────────────→│              │              │
 │               │                │ Validate     │              │
 │               │                │ Credentials  │              │
 │               │                ├─────────────→│              │
 │               │                │              │              │
 │               │                │ User Data    │              │
 │               │                │←─────────────┤              │
 │               │                │              │              │
 │               │                │ Get Profile  │              │
 │               │                ├─────────────→│              │
 │               │                │              │              │
 │               │                │ Profile Data │              │
 │               │                │←─────────────┤              │
 │               │                │              │              │
 │               │                │         Create Session      │
 │               │                ├────────────────────────────→│
 │               │                │              │              │
 │               │                │         Session Created     │
 │               │                │←────────────────────────────┤
 │               │                │              │              │
 │               │  Redirect to   │              │              │
 │               │  Dashboard     │              │              │
 │               │←───────────────┤              │              │
 │  Dashboard    │                │              │              │
 │←──────────────┤                │              │              │
 │               │                │              │              │
```

#### 3.4.2 Add Student Sequence

```
Teacher      Browser      Django View    Form Validator   MongoDB    File System
  │             │              │                │             │            │
  │ Click Add   │              │                │             │            │
  ├────────────→│              │                │             │            │
  │             │ GET /add/    │                │             │            │
  │             ├─────────────→│                │             │            │
  │             │              │                │             │            │
  │             │  Form Page   │                │             │            │
  │             │←─────────────┤                │             │            │
  │  Fill Form  │              │                │             │            │
  │←────────────┤              │                │             │            │
  │             │              │                │             │            │
  │ Submit      │              │                │             │            │
  ├────────────→│              │                │             │            │
  │             │ POST /add/   │                │             │            │
  │             ├─────────────→│                │             │            │
  │             │              │  Validate      │             │            │
  │             │              ├───────────────→│             │            │
  │             │              │                │             │            │
  │             │              │  Valid/Invalid │             │            │
  │             │              │←───────────────┤             │            │
  │             │              │                │             │            │
  │             │              │  Save Image                  │            │
  │             │              ├─────────────────────────────────────────→│
  │             │              │                │             │            │
  │             │              │  Image Path                  │            │
  │             │              │←─────────────────────────────────────────┤
  │             │              │                │             │            │
  │             │              │  Insert Student│             │            │
  │             │              ├───────────────────────────→  │            │
  │             │              │                │             │            │
  │             │              │  Student ID    │             │            │
  │             │              │←───────────────────────────  │            │
  │             │              │                │             │            │
  │             │  Success Msg │                │             │            │
  │             │  & Redirect  │                │             │            │
  │             │←─────────────┤                │             │            │
  │  Success    │              │                │             │            │
  │←────────────┤              │                │             │            │
  │             │              │                │             │            │
```

#### 3.4.3 Mark Attendance Sequence

```
Teacher     Browser     Django View    MongoDB      Calculator
  │            │             │             │              │
  │ Select Date│             │             │              │
  ├───────────→│             │             │              │
  │            │ GET /attend/│             │              │
  │            ├────────────→│             │              │
  │            │             │ Get Students│              │
  │            │             ├────────────→│              │
  │            │             │             │              │
  │            │             │ Student List│              │
  │            │             │←────────────┤              │
  │            │             │             │              │
  │            │             │ Get Marked  │              │
  │            │             ├────────────→│              │
  │            │             │             │              │
  │            │             │ Marked List │              │
  │            │             │←────────────┤              │
  │            │             │             │              │
  │            │  Show List  │             │              │
  │            │←────────────┤             │              │
  │ Display    │             │             │              │
  │←───────────┤             │             │              │
  │            │             │             │              │
  │ Mark Attend│             │             │              │
  ├───────────→│             │             │              │
  │            │ POST /mark/ │             │              │
  │            ├────────────→│             │              │
  │            │             │ Save Record │              │
  │            │             ├────────────→│              │
  │            │             │             │              │
  │            │             │ Success     │              │
  │            │             │←────────────┤              │
  │            │             │             │              │
  │            │             │ Calculate Stats            │
  │            │             ├───────────────────────────→│
  │            │             │             │              │
  │            │             │ Statistics  │              │
  │            │             │←───────────────────────────┤
  │            │             │             │              │
  │            │  Updated    │             │              │
  │            │  Page       │             │              │
  │            │←────────────┤             │              │
  │  Display   │             │             │              │
  │←───────────┤             │             │              │
  │            │             │             │              │
```

---

### 3.5 Collaboration Diagram

```
                    COLLABORATION DIAGRAM
              Student Management - Add Student Flow

┌──────────────┐  1: click_add_button()    ┌──────────────┐
│   Teacher    │──────────────────────────→│   Browser    │
│   (Actor)    │                            │              │
└──────────────┘                            └──────┬───────┘
       ↑                                           │
       │                                           │
       │ 7: display_success()                     │
       │                                           │
       └───────────────────────────────────────────┘
                                                   │
                                    2: request_form()
                                                   │
                                                   ↓
                                          ┌────────────────┐
                                          │  Django View   │
                                          │  (Controller)  │
                                          └────────┬───────┘
                                                   │
                                    3: validate_input()
                                                   │
                                                   ↓
                                          ┌────────────────┐
                                          │  StudentForm   │
                                          │  (Validator)   │
                                          └────────┬───────┘
                                                   │
                                    4: is_valid()  │
                                                   │
                    ┌──────────────────────────────┴────────────────────┐
                    │                                                    │
         5a: save_image()                                    5b: create_student()
                    │                                                    │
                    ↓                                                    ↓
          ┌──────────────────┐                              ┌──────────────────┐
          │   File System    │                              │     MongoDB      │
          │   (Storage)      │                              │   (Database)     │
          └──────────────────┘                              └──────────────────┘
                    │                                                    │
         6a: return_path()                                  6b: return_id()
                    │                                                    │
                    └────────────────────┬───────────────────────────────┘
                                         │
                                         ↓
                                  ┌─────────────┐
                                  │   Result    │
                                  │  (Success)  │
                                  └─────────────┘

Message Flow:
1. Teacher clicks "Add Student" button
2. Browser requests form from Django View
3. Django View validates input using StudentForm
4. StudentForm checks if data is valid
5a. Save profile picture to File System
5b. Create student record in MongoDB
6a. File System returns image path
6b. MongoDB returns student ID
7. Display success message to Teacher
```

---

### 3.6 Data Dictionary

#### 3.6.1 Students Collection

| Field Name | Data Type | Size | Constraints | Description |
|------------|-----------|------|-------------|-------------|
| _id | ObjectId | 12 bytes | Primary Key, Auto-generated | Unique identifier |
| name | String | 100 chars | Required, Not Null | Student full name |
| email | String | 100 chars | Required, Unique, Email format | Student email address |
| phone | String | 15 chars | Required, Numeric | Contact number |
| course | String | 100 chars | Required, Predefined list | Course enrolled |
| grade | String | 5 chars | Required, Grade format | Current grade (A+, A, B+, etc.) |
| profile_picture | String | 255 chars | Optional | Path to profile image |
| enrollment_date | DateTime | 8 bytes | Auto-generated | Date of enrollment |

**Sample Data:**
```json
{
  "_id": ObjectId("507f1f77bcf86cd799439011"),
  "name": "John Doe",
  "email": "john.doe@example.com",
  "phone": "1234567890",
  "course": "Computer Science",
  "grade": "A+",
  "profile_picture": "profile_pictures/20241202_john_doe.jpg",
  "enrollment_date": ISODate("2024-12-02T10:30:00Z")
}
```

#### 3.6.2 Attendance Collection

| Field Name | Data Type | Size | Constraints | Description |
|------------|-----------|------|-------------|-------------|
| _id | ObjectId | 12 bytes | Primary Key | Unique identifier |
| student_id | String | 24 chars | Required, Foreign Key | Reference to student |
| student_name | String | 100 chars | Required | Student name |
| date | String | 10 chars | Required, Date format | Attendance date (YYYY-MM-DD) |
| status | String | 20 chars | Required, Enum | present/absent/late/excused |
| remarks | String | 500 chars | Optional | Additional notes |
| created_at | DateTime | 8 bytes | Auto-generated | Record creation time |

**Sample Data:**
```json
{
  "_id": ObjectId("507f1f77bcf86cd799439012"),
  "student_id": "507f1f77bcf86cd799439011",
  "student_name": "John Doe",
  "date": "2024-12-02",
  "status": "present",
  "remarks": "",
  "created_at": ISODate("2024-12-02T09:00:00Z")
}
```

#### 3.6.3 Assignments Collection

| Field Name | Data Type | Size | Constraints | Description |
|------------|-----------|------|-------------|-------------|
| _id | ObjectId | 12 bytes | Primary Key | Unique identifier |
| title | String | 200 chars | Required | Assignment title |
| description | String | 2000 chars | Required | Assignment details |
| course | String | 100 chars | Required | Course name |
| due_date | DateTime | 8 bytes | Required | Submission deadline |
| total_marks | Integer | 4 bytes | Required, Positive | Maximum marks |
| created_date | DateTime | 8 bytes | Auto-generated | Creation timestamp |

**Sample Data:**
```json
{
  "_id": ObjectId("507f1f77bcf86cd799439013"),
  "title": "Python Programming Project",
  "description": "Create a web application using Django",
  "course": "Computer Science",
  "due_date": ISODate("2024-12-10T23:59:59Z"),
  "total_marks": 100,
  "created_date": ISODate("2024-12-02T10:00:00Z")
}
```

#### 3.6.4 Submissions Collection

| Field Name | Data Type | Size | Constraints | Description |
|------------|-----------|------|-------------|-------------|
| _id | ObjectId | 12 bytes | Primary Key | Unique identifier |
| assignment_id | String | 24 chars | Required, Foreign Key | Reference to assignment |
| student_id | String | 24 chars | Required, Foreign Key | Reference to student |
| student_name | String | 100 chars | Required | Student name |
| submission_text | String | 5000 chars | Required | Submission content |
| submission_date | DateTime | 8 bytes | Auto-generated | Submission timestamp |
| status | String | 20 chars | Required | submitted/graded |
| marks_obtained | Integer | 4 bytes | Optional | Marks received |
| feedback | String | 1000 chars | Optional | Teacher feedback |

**Sample Data:**
```json
{
  "_id": ObjectId("507f1f77bcf86cd799439014"),
  "assignment_id": "507f1f77bcf86cd799439013",
  "student_id": "507f1f77bcf86cd799439011",
  "student_name": "John Doe",
  "submission_text": "Here is my Django project...",
  "submission_date": ISODate("2024-12-08T15:30:00Z"),
  "status": "graded",
  "marks_obtained": 95,
  "feedback": "Excellent work! Well structured code."
}
```

#### 3.6.5 User Profiles Collection

| Field Name | Data Type | Size | Constraints | Description |
|------------|-----------|------|-------------|-------------|
| _id | ObjectId | 12 bytes | Primary Key | Unique identifier |
| username | String | 150 chars | Required, Unique | Username |
| email | String | 254 chars | Required, Unique | Email address |
| role | String | 20 chars | Required, Enum | administrator/teacher/student |
| student_id | String | 24 chars | Optional | Link to student record |
| created_date | DateTime | 8 bytes | Auto-generated | Profile creation date |

**Sample Data:**
```json
{
  "_id": ObjectId("507f1f77bcf86cd799439015"),
  "username": "john_student",
  "email": "john.doe@example.com",
  "role": "student",
  "student_id": "507f1f77bcf86cd799439011",
  "created_date": ISODate("2024-12-02T10:30:00Z")
}
```

---

### 3.7 ER Diagram (Entity Relationship Diagram)

```
┌─────────────────────────────────────────────────────────────────┐
│                     ENTITY RELATIONSHIP DIAGRAM                  │
│                  Student Management System                       │
└─────────────────────────────────────────────────────────────────┘


┌──────────────────┐
│      User        │
│ ──────────────── │
│ PK: id           │
│    username      │
│    email         │
│    password      │
│    is_active     │
│    date_joined   │
└────────┬─────────┘
         │
         │ 1:1
         │ has
         ↓
┌──────────────────┐
│   UserProfile    │
│ ──────────────── │
│ PK: id           │
│ FK: user_id      │
│    username      │
│    email         │
│    role          │
│    student_id    │
│    created_date  │
└──────────────────┘


┌──────────────────┐                    ┌──────────────────┐
│     Student      │                    │    Attendance    │
│ ──────────────── │                    │ ──────────────── │
│ PK: id           │ 1                  │ PK: id           │
│    name          │────────────────────│ FK: student_id   │
│    email         │        has    ∞    │    student_name  │
│    phone         │                    │    date          │
│    course        │                    │    status        │
│    grade         │                    │    remarks       │
│    profile_pic   │                    │    created_at    │
│    enroll_date   │                    └──────────────────┘
└────────┬─────────┘
         │
         │ 1
         │ submits
         │ ∞
         ↓
┌──────────────────┐                    ┌──────────────────┐
│   Submission     │                    │   Assignment     │
│ ──────────────── │ ∞            1     │ ──────────────── │
│ PK: id           │────────────────────│ PK: id           │
│ FK: assignment_id│      for           │    title         │
│ FK: student_id   │                    │    description   │
│    student_name  │                    │    course        │
│    sub_text      │                    │    due_date      │
│    sub_date      │                    │    total_marks   │
│    status        │                    │    created_date  │
│    marks_obtained│                    └──────────────────┘
│    feedback      │
└──────────────────┘


Relationships:
─────────────────
1. User ←→ UserProfile (1:1) - One user has one profile
2. Student ←→ Attendance (1:∞) - One student has many attendance records
3. Student ←→ Submission (1:∞) - One student has many submissions
4. Assignment ←→ Submission (1:∞) - One assignment has many submissions
```

---

*End of Part 2 - Section 1*

**Note:** This completes the Analysis and Design section. The remaining sections will be created in Part 3:
- Test Procedures and Implementation
- Screenshots
- Source Code
- Conclusion
- Bibliography

Would you like me to continue with Part 3?

