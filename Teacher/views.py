from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponseForbidden
from .models import Department, Subject, Teacher
from Authentication.models import CustomUser
from Dashboard.decorators import role_required
from Dashboard.utils import create_notification


# Department Views
@role_required('admin')
def department_list(request):
    departments = Department.objects.all().order_by('name')
    context = {'departments': departments}
    return render(request, 'teacher/departments.html', context)


@role_required('admin')
def view_department(request, slug):
    department = get_object_or_404(Department, slug=slug)
    context = {'department': department}
    return render(request, 'teacher/department-details.html', context)


@role_required('admin')
def add_department(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()
        head_of_department_id = request.POST.get('head_of_department')
        
        if not name:
            messages.error(request, 'Department name is required.')
            return render(request, 'teacher/add-department.html')
        
        if Department.objects.filter(name=name).exists():
            messages.error(request, 'Department with this name already exists.')
            return render(request, 'teacher/add-department.html')
        
        try:
            head_of_department = None
            if head_of_department_id:
                head_of_department = CustomUser.objects.get(id=head_of_department_id, is_teacher=True)
            
            department = Department.objects.create(
                name=name,
                description=description,
                head_of_department=head_of_department
            )
            
            create_notification(request.user, f"Added Department: {department.name}")
            messages.success(request, f"Department '{department.name}' added successfully!")
            return redirect('department_list')
            
        except Exception as e:
            messages.error(request, f"Error adding department: {str(e)}")
    
    teachers = CustomUser.objects.filter(is_teacher=True)
    context = {'teachers': teachers}
    return render(request, 'teacher/add-department.html', context)


@role_required('admin')
def edit_department(request, slug):
    department = get_object_or_404(Department, slug=slug)
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        description = request.POST.get('description', '').strip()
        head_of_department_id = request.POST.get('head_of_department')
        
        if not name:
            messages.error(request, 'Department name is required.')
            return render(request, 'teacher/edit-department.html', {'department': department})
        
        if Department.objects.filter(name=name).exclude(id=department.id).exists():
            messages.error(request, 'Department with this name already exists.')
            return render(request, 'teacher/edit-department.html', {'department': department})
        
        try:
            department.name = name
            department.description = description
            
            if head_of_department_id:
                department.head_of_department = CustomUser.objects.get(id=head_of_department_id, is_teacher=True)
            else:
                department.head_of_department = None
            
            department.save()
            
            create_notification(request.user, f"Updated Department: {department.name}")
            messages.success(request, f"Department '{department.name}' updated successfully!")
            return redirect('department_list')
            
        except Exception as e:
            messages.error(request, f"Error updating department: {str(e)}")
    
    teachers = CustomUser.objects.filter(is_teacher=True)
    context = {'department': department, 'teachers': teachers}
    return render(request, 'teacher/edit-department.html', context)


@role_required('admin')
def delete_department(request, slug):
    if request.method == 'POST':
        department = get_object_or_404(Department, slug=slug)
        department_name = department.name
        department.delete()
        create_notification(request.user, f"Deleted Department: {department_name}")
        messages.success(request, f"Department '{department_name}' deleted successfully!")
        return redirect('department_list')
    return HttpResponseForbidden()


# Subject Views
@role_required('admin')
def subject_list(request):
    subjects = Subject.objects.select_related('department').all().order_by('name')
    context = {'subjects': subjects}
    return render(request, 'teacher/subjects.html', context)


@role_required('admin')
def view_subject(request, slug):
    subject = get_object_or_404(Subject, slug=slug)
    context = {'subject': subject}
    return render(request, 'teacher/subject-details.html', context)


@role_required('admin')
def add_subject(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        code = request.POST.get('code', '').strip().upper()
        description = request.POST.get('description', '').strip()
        department_id = request.POST.get('department')
        credits = request.POST.get('credits', 3)
        
        if not all([name, code, department_id]):
            messages.error(request, 'Name, code, and department are required.')
            return render(request, 'teacher/add-subject.html')
        
        if Subject.objects.filter(code=code).exists():
            messages.error(request, 'Subject with this code already exists.')
            return render(request, 'teacher/add-subject.html')
        
        try:
            department = Department.objects.get(id=department_id)
            subject = Subject.objects.create(
                name=name,
                code=code,
                description=description,
                department=department,
                credits=int(credits)
            )
            
            create_notification(request.user, f"Added Subject: {subject.name} ({subject.code})")
            messages.success(request, f"Subject '{subject.name}' added successfully!")
            return redirect('subject_list')
            
        except Exception as e:
            messages.error(request, f"Error adding subject: {str(e)}")
    
    departments = Department.objects.all()
    context = {'departments': departments}
    return render(request, 'teacher/add-subject.html', context)


@role_required('admin')
def edit_subject(request, slug):
    subject = get_object_or_404(Subject, slug=slug)
    
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        code = request.POST.get('code', '').strip().upper()
        description = request.POST.get('description', '').strip()
        department_id = request.POST.get('department')
        credits = request.POST.get('credits', 3)
        
        if not all([name, code, department_id]):
            messages.error(request, 'Name, code, and department are required.')
            return render(request, 'teacher/edit-subject.html', {'subject': subject})
        
        if Subject.objects.filter(code=code).exclude(id=subject.id).exists():
            messages.error(request, 'Subject with this code already exists.')
            return render(request, 'teacher/edit-subject.html', {'subject': subject})
        
        try:
            subject.name = name
            subject.code = code
            subject.description = description
            subject.department = Department.objects.get(id=department_id)
            subject.credits = int(credits)
            subject.save()
            
            create_notification(request.user, f"Updated Subject: {subject.name} ({subject.code})")
            messages.success(request, f"Subject '{subject.name}' updated successfully!")
            return redirect('subject_list')
            
        except Exception as e:
            messages.error(request, f"Error updating subject: {str(e)}")
    
    departments = Department.objects.all()
    context = {'subject': subject, 'departments': departments}
    return render(request, 'teacher/edit-subject.html', context)


@role_required('admin')
def delete_subject(request, slug):
    if request.method == 'POST':
        subject = get_object_or_404(Subject, slug=slug)
        subject_name = f"{subject.name} ({subject.code})"
        subject.delete()
        create_notification(request.user, f"Deleted Subject: {subject_name}")
        messages.success(request, f"Subject '{subject_name}' deleted successfully!")
        return redirect('subject_list')
    return HttpResponseForbidden()


# Teacher Views
@role_required('admin', 'teacher')
def teacher_list(request):
    teachers = Teacher.objects.select_related('user', 'department').all().order_by('user__first_name')
    context = {'teachers': teachers}
    return render(request, 'teacher/teachers.html', context)


@role_required('admin')
def add_teacher(request):
    if request.method == 'POST':
        # User information
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        email = request.POST.get('email', '').strip()
        
        # Teacher information
        employee_id = request.POST.get('employee_id', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        department_id = request.POST.get('department')
        qualification = request.POST.get('qualification', '').strip()
        experience_years = request.POST.get('experience_years', 0)
        joining_date = request.POST.get('joining_date')
        salary = request.POST.get('salary')
        profile_image = request.FILES.get('profile_image')
        
        if not all([first_name, last_name, email, employee_id, phone, joining_date]):
            messages.error(request, 'All required fields must be filled.')
            departments = Department.objects.all()
            context = {'departments': departments}
            return render(request, 'teacher/add-teacher.html', context)
        
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, 'User with this email already exists.')
            departments = Department.objects.all()
            context = {'departments': departments}
            return render(request, 'teacher/add-teacher.html', context)
        
        if CustomUser.objects.filter(username=employee_id).exists():
            messages.error(request, f'User account with username {employee_id} already exists.')
            departments = Department.objects.all()
            context = {'departments': departments}
            return render(request, 'teacher/add-teacher.html', context)
        
        if Teacher.objects.filter(employee_id=employee_id).exists():
            messages.error(request, 'Teacher with this employee ID already exists.')
            departments = Department.objects.all()
            context = {'departments': departments}
            return render(request, 'teacher/add-teacher.html', context)
        
        try:
            # Create user with default password
            # Default password: Teacher@123
            user = CustomUser.objects.create_user(
                username=employee_id,
                email=email,
                first_name=first_name,
                last_name=last_name,
                password='Teacher@123',
                is_teacher=True,
                must_change_password=True
            )
            
            # Create teacher
            teacher = Teacher(
                user=user,
                employee_id=employee_id,
                phone=phone,
                address=address,
                qualification=qualification,
                experience_years=int(experience_years) if experience_years else 0,
                joining_date=joining_date,
                profile_image=profile_image
            )
            
            if department_id:
                teacher.department = Department.objects.get(id=department_id)
            
            if salary:
                teacher.salary = float(salary)
            
            teacher.save()
            
            create_notification(request.user, f"Added Teacher: {teacher.full_name}")
            messages.success(request, f"Teacher '{teacher.full_name}' added successfully! Login: {employee_id}, Password: Teacher@123")
            return redirect('teacher_list')
            
        except Exception as e:
            messages.error(request, f"Error adding teacher: {str(e)}")
    
    departments = Department.objects.all()
    context = {'departments': departments}
    return render(request, 'teacher/add-teacher.html', context)


@role_required('admin', 'teacher')
def view_teacher(request, slug):
    teacher = get_object_or_404(Teacher, slug=slug)
    context = {'teacher': teacher}
    return render(request, 'teacher/teacher-details.html', context)


@role_required('admin')
def edit_teacher(request, slug):
    teacher = get_object_or_404(Teacher, slug=slug)
    
    if request.method == 'POST':
        # Update user information
        teacher.user.first_name = request.POST.get('first_name', '').strip()
        teacher.user.last_name = request.POST.get('last_name', '').strip()
        teacher.user.email = request.POST.get('email', '').strip()
        teacher.user.username = teacher.user.email
        teacher.user.save()
        
        # Update teacher information
        teacher.employee_id = request.POST.get('employee_id', '').strip()
        teacher.phone = request.POST.get('phone', '').strip()
        teacher.address = request.POST.get('address', '').strip()
        teacher.qualification = request.POST.get('qualification', '').strip()
        teacher.experience_years = int(request.POST.get('experience_years', 0))
        teacher.joining_date = request.POST.get('joining_date')
        
        department_id = request.POST.get('department')
        if department_id:
            teacher.department = Department.objects.get(id=department_id)
        else:
            teacher.department = None
        
        salary = request.POST.get('salary')
        if salary:
            teacher.salary = float(salary)
        
        profile_image = request.FILES.get('profile_image')
        if profile_image:
            teacher.profile_image = profile_image
        
        teacher.is_active = request.POST.get('is_active') == 'on'
        teacher.save()
        
        create_notification(request.user, f"Updated Teacher: {teacher.full_name}")
        messages.success(request, f"Teacher '{teacher.full_name}' updated successfully!")
        return redirect('teacher_list')
    
    departments = Department.objects.all()
    context = {'teacher': teacher, 'departments': departments}
    return render(request, 'teacher/edit-teacher.html', context)


@role_required('admin')
def delete_teacher(request, slug):
    if request.method == 'POST':
        teacher = get_object_or_404(Teacher, slug=slug)
        teacher_name = teacher.full_name
        user = teacher.user
        teacher.delete()
        user.delete()  # Also delete the associated user
        create_notification(request.user, f"Deleted Teacher: {teacher_name}")
        messages.success(request, f"Teacher '{teacher_name}' deleted successfully!")
        return redirect('teacher_list')
    return HttpResponseForbidden()



# Student Results Entry Views
@role_required('teacher')
def enter_results(request):
    """View for teachers to select a student to enter results"""
    from Student.models import Student
    
    # Get all students
    students = Student.objects.all().order_by('student_class', 'first_name')
    
    # Filter by class if provided
    selected_class = request.GET.get('class', '')
    if selected_class:
        students = students.filter(student_class=selected_class)
    
    # Get unique classes for filter
    classes = Student.objects.values_list('student_class', flat=True).distinct().order_by('student_class')
    
    context = {
        'students': students,
        'classes': classes,
        'selected_class': selected_class,
    }
    return render(request, 'teacher/enter-results.html', context)


@role_required('teacher')
def enter_student_result(request, student_slug):
    """View for teachers to enter results for a specific student"""
    from Student.models import Student
    from Management.models import Exam
    
    student = get_object_or_404(Student, slug=student_slug)
    subjects = Subject.objects.all().order_by('name')
    
    # Try to get exams for student's class first
    exams = Exam.objects.filter(class_name=student.student_class).order_by('-start_date')
    
    # If no exams found for student's class, show all exams
    if not exams.exists():
        exams = Exam.objects.all().order_by('-start_date')
        no_class_exams = True
    else:
        no_class_exams = False
    
    if request.method == 'POST':
        exam_id = request.POST.get('exam')
        subject_id = request.POST.get('subject')
        marks_obtained = request.POST.get('marks_obtained')
        total_marks = request.POST.get('total_marks')
        grade = request.POST.get('grade')
        remarks = request.POST.get('remarks', '').strip()
        
        if not all([exam_id, subject_id, marks_obtained, total_marks]):
            messages.error(request, 'All required fields must be filled.')
            context = {
                'student': student,
                'subjects': subjects,
                'exams': exams,
                'no_class_exams': no_class_exams,
            }
            return render(request, 'teacher/enter-student-result.html', context)
        
        try:
            from decimal import Decimal
            
            exam = Exam.objects.get(id=exam_id)
            subject = Subject.objects.get(id=subject_id)
            
            marks_obtained_decimal = Decimal(marks_obtained)
            total_marks_decimal = Decimal(total_marks)
            
            # Validate marks
            if marks_obtained_decimal > total_marks_decimal:
                messages.error(request, 'Marks obtained cannot be greater than total marks.')
                context = {
                    'student': student,
                    'subjects': subjects,
                    'exams': exams,
                    'no_class_exams': no_class_exams,
                }
                return render(request, 'teacher/enter-student-result.html', context)
            
            # Save or update result
            from Student.models import Result
            
            result, created = Result.objects.update_or_create(
                student=student,
                exam=exam,
                subject=subject,
                defaults={
                    'marks_obtained': marks_obtained_decimal,
                    'total_marks': total_marks_decimal,
                    'grade': grade if grade else '',
                    'remarks': remarks,
                    'entered_by': request.user,
                }
            )
            
            action = "entered" if created else "updated"
            create_notification(
                request.user,
                f"{action.capitalize()} result for {student.first_name} {student.last_name} - {subject.name}: {marks_obtained}/{total_marks} ({grade})"
            )
            
            messages.success(request, f'Result {action} successfully for {student.first_name} {student.last_name}!')
            return redirect('enter_results')
            
        except Exam.DoesNotExist:
            messages.error(request, 'Selected exam does not exist.')
        except Subject.DoesNotExist:
            messages.error(request, 'Selected subject does not exist.')
        except ValueError:
            messages.error(request, 'Please enter valid numeric values for marks.')
        except Exception as e:
            messages.error(request, f'Error entering result: {str(e)}')
    
    context = {
        'student': student,
        'subjects': subjects,
        'exams': exams,
        'no_class_exams': no_class_exams,
    }
    return render(request, 'teacher/enter-student-result.html', context)

