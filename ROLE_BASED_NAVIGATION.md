# Role-Based Navigation System

## Overview
The sidebar navigation now shows different menu items based on the user's role, providing a clean and focused interface for each user type.

## Navigation by Role

### 🎓 Student Users
**What students can see:**
- Dashboard (Student Dashboard only)
- Students (View student list only)
- My Fees
- Exam Results  
- Time Table
- Library

**What students CANNOT see:**
- Admin/Teacher dashboards
- Add/Edit student functions
- Teacher management
- Departments
- Subjects
- Accounts/Management sections

### 👨‍🏫 Teacher Users
**What teachers can see:**
- Dashboard (Teacher Dashboard only)
- Students (View list + Add new students)
- Teachers (View teacher list)
- Time Table
- Library

**What teachers CANNOT see:**
- Admin dashboard
- Add teacher function (admin only)
- Departments
- Subjects
- Accounts/Management sections

### 👨‍💼 Admin Users
**What admins can see:**
- Dashboard (Admin Dashboard only)
- Students (Full CRUD access)
- Teachers (Full management + Add teachers)
- Departments (Full management)
- Subjects (Full management)
- Management section:
  - Accounts
  - Holiday
  - Exam List
  - Events
- Time Table
- Library

## Demo Users
Use these accounts to test different role access:

```
Admin: admin@example.com / admin123
Teacher: teacher@example.com / teacher123  
Student: student@example.com / student123
```

## Technical Implementation

### Base Template Logic
The `templates/Home/base.html` uses Django template conditionals:

```html
{% if user.is_student %}
  <!-- Student-only menu items -->
{% endif %}

{% if user.is_teacher or user.is_admin %}
  <!-- Teacher and Admin menu items -->
{% endif %}

{% if user.is_admin %}
  <!-- Admin-only menu items -->
{% endif %}
```

### View-Level Protection
All views are protected with the `@role_required` decorator:

```python
@role_required('student')
def dashboard(request):
    # Student dashboard

@role_required('admin', 'teacher')  
def add_student(request):
    # Only admin and teachers can add students

@role_required('admin')
def admin_dashboard(request):
    # Admin-only dashboard
```

## Benefits

1. **Clean Interface**: Users only see relevant options
2. **Security**: Menu items match actual permissions
3. **User Experience**: Reduces confusion and clutter
4. **Scalable**: Easy to add new roles or modify permissions

## Testing the Navigation

1. Login with different demo accounts
2. Observe how the sidebar changes based on role
3. Try accessing restricted URLs directly (should redirect with error message)
4. Verify that each role sees appropriate dashboard and menu items

The navigation system now provides a proper role-based experience where students see a simplified interface focused on their needs, while admins have access to all management functions.