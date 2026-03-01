# Login Guide - Understanding Different Admin Panels

## 🔐 Two Different Admin Interfaces

Your application has **TWO** different admin interfaces:

### 1. Django Admin Panel (Built-in)
**URL:** http://localhost:8000/admin/
**Purpose:** Database management, technical administration
**Requirements:** 
- `is_staff = True`
- `is_superuser = True` (for full access)

### 2. Application Admin Dashboard (Custom)
**URL:** http://localhost:8000/admin-dashboard/
**Purpose:** School management, daily operations
**Requirements:**
- `is_admin = True`

## 🎯 Which One Should You Use?

### For Daily School Management:
✅ **Use Application Admin Dashboard**
- URL: http://localhost:8000/login/ (then redirects to admin-dashboard)
- Beautiful, custom interface
- Student management
- Teacher management
- Fee collection
- Salary management
- Events, Exams, Holidays
- All school operations

### For Technical/Database Management:
✅ **Use Django Admin Panel**
- URL: http://localhost:8000/admin/
- Django's built-in interface
- Direct database access
- User management
- Model administration
- Technical operations

## 📝 Your Admin Users

Based on the database check, you have these admin users:

### User 1: ezedin
- **Username:** ezedin
- **Email:** ezedin@gmail.com
- **Can access Django Admin:** ✅ Yes (is_staff=True, is_superuser=True)
- **Can access App Dashboard:** ✅ Yes (is_admin=True)

### User 2: admin@example.com
- **Username:** admin@example.com
- **Email:** admin@example.com
- **Can access Django Admin:** ✅ Yes (is_staff=True, is_superuser=True)
- **Can access App Dashboard:** ✅ Yes (is_admin=True)

## 🚀 How to Login

### For Application Admin Dashboard (Recommended):

1. **Go to:** http://localhost:8000/login/
2. **Enter credentials:**
   - Username: `ezedin` (or `admin@example.com`)
   - Password: Your password
3. **Click:** Login
4. **Result:** Redirected to beautiful admin dashboard

### For Django Admin Panel (Technical):

1. **Go to:** http://localhost:8000/admin/
2. **Enter credentials:**
   - Username: `ezedin` (or `admin@example.com`)
   - Password: Your password
3. **Click:** Log in
4. **Result:** Django admin interface

## ❌ Common Error Explained

**Error Message:**
```
Please enter the correct username and password for a staff account.
Note that both fields may be case-sensitive.
```

**This error appears when:**
- You're trying to access `/admin/` (Django admin)
- But the user doesn't have `is_staff=True`

**Your admin users DO have `is_staff=True`, so this error means:**
1. Wrong username or password
2. Typo in credentials
3. Password is case-sensitive

## ✅ Solution

### If you forgot the password:

**Option 1: Reset via Django shell**
```bash
python manage.py shell
```
```python
from Authentication.models import CustomUser
user = CustomUser.objects.get(username='ezedin')
user.set_password('newpassword123')
user.save()
exit()
```

**Option 2: Create a new superuser**
```bash
python manage.py createsuperuser
```

**Option 3: Use demo users**
```bash
python manage.py create_demo_users
```
This creates:
- Admin: admin@example.com / admin123
- Teacher: teacher@example.com / teacher123
- Student: student@example.com / student123

## 🎯 Recommended Login Flow

### For Admins:
1. Go to: http://localhost:8000/login/
2. Login with admin credentials
3. See beautiful admin dashboard
4. Manage school operations

### For Teachers:
1. Go to: http://localhost:8000/login/
2. Login with teacher credentials
3. See teacher dashboard
4. View students, events, exams

### For Students:
1. Go to: http://localhost:8000/login/
2. Login with student credentials
3. See student dashboard
4. View fees, results, timetable

## 🔧 Quick Test

Try these demo credentials:

**Admin:**
- Username: `admin@example.com`
- Password: `admin123`
- Access: http://localhost:8000/login/

**Teacher:**
- Username: `teacher@example.com`
- Password: `teacher123`
- Access: http://localhost:8000/login/

**Student:**
- Username: `student@example.com`
- Password: `student123`
- Access: http://localhost:8000/login/

## 📊 User Permissions Summary

| User Type | is_admin | is_staff | is_superuser | Access |
|-----------|----------|----------|--------------|--------|
| Admin | ✅ True | ✅ True | ✅ True | Full access to both |
| Teacher | ❌ False | ❌ False | ❌ False | App dashboard only |
| Student | ❌ False | ❌ False | ❌ False | App dashboard only |

## 🎉 Summary

- **For school management:** Use http://localhost:8000/login/
- **For technical admin:** Use http://localhost:8000/admin/
- **Your admin users work for both!**
- **If password error:** Reset password or use demo credentials

The error you're seeing is likely just a wrong password. Try the demo credentials or reset your password!
