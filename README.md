# Student Management System

A Django-based student management system with role-based access control for admins, teachers, and students.

## Features

- User authentication with role-based access (Admin, Teacher, Student)
- **Role-based navigation** - Different sidebar menus for each user type
- Student CRUD operations with proper permissions
- Parent information management
- Notification system with real-time updates
- Password reset functionality
- Role-specific dashboards
- Enhanced admin interface

## Setup Instructions

1. **Create a virtual environment**
   ```bash
   python -m venv env
   source env/bin/activate  # On Windows: env\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   - Copy `.env.example` to `.env`
   - Update the values in `.env` with your configuration

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create demo users (optional)**
   ```bash
   python manage.py create_demo_users
   ```
   This creates:
   - Admin: admin@example.com / admin123
   - Teacher: teacher@example.com / teacher123
   - Student: student@example.com / student123

7. **Create a superuser (if not using demo users)**
   ```bash
   python manage.py createsuperuser
   ```

8. **Run the development server**
   ```bash
   python manage.py runserver
   ```

## User Roles & Navigation

- **Admin**: Full access to all features, can manage students, teachers, and view all data
  - Sees: Admin dashboard, full student management, teacher management, departments, subjects, accounts
- **Teacher**: Can add, edit, and view students
  - Sees: Teacher dashboard, student management (add/edit), basic teacher list
- **Student**: Can view their own dashboard and limited information
  - Sees: Student dashboard, student list (view only), personal features (fees, results, timetable)

**Navigation automatically adapts** based on user role - students see a simplified menu while admins have access to all management functions.

## Project Structure

- `Authentication/`: User authentication and authorization
- `Dashboard/`: Dashboard views and notifications
- `Student/`: Student and parent management
- `templates/`: HTML templates
- `static/`: Static files (CSS, JS, images)
- `media/`: User-uploaded files

## Production Deployment

For production deployment:

1. Use `main/settings_production.py` settings
2. Set environment variables properly
3. Use a proper database (PostgreSQL recommended)
4. Configure a web server (nginx + gunicorn)
5. Set up SSL certificates
6. Configure proper email backend

## Management Commands

- `python manage.py create_demo_users` - Creates demo users for testing
- `python manage.py check --deploy` - Check for deployment issues

## Security Notes

- Never commit `.env` file to version control
- Change `SECRET_KEY` in production
- Set `DEBUG=False` in production
- Configure proper `ALLOWED_HOSTS` in production
- Use proper email backend for production (not console backend)
