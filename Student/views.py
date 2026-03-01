from django.contrib import messages
from Student.models import Parent, Student
from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render
from Dashboard.utils import create_notification
from Dashboard.decorators import role_required


@role_required('admin', 'teacher')
def add_student(request):
    if request.method == "POST":
        # --- Student Data ---
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        student_id = request.POST.get('student_id')
        gender = request.POST.get('gender')
        date_of_birth = request.POST.get('date_of_birth')
        student_class = request.POST.get('student_class')
        religion = request.POST.get('religion')
        joining_date = request.POST.get('joining_date')
        mobile_number = request.POST.get('mobile_number')
        admission_number = request.POST.get('admission_number')
        section = request.POST.get('section')
        student_image = request.FILES.get('student_image')

        # --- Parent Data ---
        father_name = request.POST.get('father_name')
        father_occupation = request.POST.get('father_occupation')
        father_mobile = request.POST.get('father_mobile')
        father_email = request.POST.get('father_email')
        mother_name = request.POST.get('mother_name')
        mother_occupation = request.POST.get('mother_occupation')
        mother_mobile = request.POST.get('mother_mobile')
        mother_email = request.POST.get('mother_email')
        present_address = request.POST.get('present_address')
        permanent_address = request.POST.get('permanent_address')

        try:
            from Authentication.models import CustomUser
            
            # Check if student_id already exists
            if Student.objects.filter(student_id=student_id).exists():
                messages.error(request, f"Student with ID {student_id} already exists.")
                return render(request, 'student/add-student.html')
            
            # Check if user with this student_id already exists
            if CustomUser.objects.filter(username=student_id).exists():
                messages.error(request, f"User account with username {student_id} already exists.")
                return render(request, 'student/add-student.html')
            
            # Create user account for student
            # Default password: Student@123
            user = CustomUser.objects.create_user(
                username=student_id,
                email=father_email if father_email else f"{student_id}@school.com",
                password='Student@123',
                first_name=first_name,
                last_name=last_name,
                is_student=True,
                must_change_password=True
            )
            
            # Save parent
            parent = Parent.objects.create(
                father_name=father_name,
                father_occupation=father_occupation,
                father_mobile=father_mobile,
                father_email=father_email,
                mother_name=mother_name,
                mother_occupation=mother_occupation,
                mother_mobile=mother_mobile,
                mother_email=mother_email,
                present_address=present_address,
                permanent_address=permanent_address
            )

            # Save student
            student = Student(
                user=user,
                first_name=first_name,
                last_name=last_name,
                student_id=student_id,
                gender=gender,
                date_of_birth=date_of_birth,
                student_class=student_class,
                religion=religion,
                joining_date=joining_date,
                mobile_number=mobile_number,
                admission_number=admission_number,
                section=section,
                student_image=student_image,
                parent=parent
            )
            student.save()

            # Create notification
            create_notification(request.user, f"Added Student: {student.first_name} {student.last_name}")

            messages.success(request, f"Student {student} added successfully! Login: {student_id}, Password: Student@123")
            return redirect('student_list')

        except Exception as e:
            messages.error(request, f"Error adding student: {str(e)}")

    return render(request, 'student/add-student.html')


@role_required('admin', 'teacher', 'student')
def view_student(request, slug):
    student = get_object_or_404(Student, student_id=slug)
    context = {'student': student}
    return render(request, "student/student-details.html", context)


@role_required('admin', 'teacher', 'student')
def student_list(request):
    student_list = Student.objects.select_related('parent').all()
    context = {'student_list': student_list}
    return render(request, "student/students.html", context)


@role_required('admin', 'teacher')
def edit_student(request, slug):
    student = get_object_or_404(Student, slug=slug)
    parent = getattr(student, 'parent', None)

    if request.method == "POST":
        # Student fields
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.student_id = request.POST.get('student_id')
        student.gender = request.POST.get('gender')
        student.date_of_birth = request.POST.get('date_of_birth')
        student.student_class = request.POST.get('student_class')
        student.religion = request.POST.get('religion')
        student.joining_date = request.POST.get('joining_date')
        student.mobile_number = request.POST.get('mobile_number')
        student.admission_number = request.POST.get('admission_number')
        student.section = request.POST.get('section')
        student_image = request.FILES.get('student_image')
        if student_image:
            student.student_image = student_image
        student.save()

        # Parent fields
        if parent:
            parent.father_name = request.POST.get('father_name')
            parent.father_occupation = request.POST.get('father_occupation')
            parent.father_mobile = request.POST.get('father_mobile')
            parent.father_email = request.POST.get('father_email')
            parent.mother_name = request.POST.get('mother_name')
            parent.mother_occupation = request.POST.get('mother_occupation')
            parent.mother_mobile = request.POST.get('mother_mobile')
            parent.mother_email = request.POST.get('mother_email')
            parent.present_address = request.POST.get('present_address')
            parent.permanent_address = request.POST.get('permanent_address')
            parent.save()

        create_notification(request.user, f"Updated Student: {student.first_name} {student.last_name}")

        return redirect("student_list")

    return render(request, "student/edit-student.html", {'student': student, 'parent': parent})


@role_required('admin')
def delete_student(request, slug):
    if request.method == "POST":
        student = get_object_or_404(Student, slug=slug)
        student_name = f"{student.first_name} {student.last_name}"
        student.delete()
        create_notification(request.user, f"Deleted Student: {student_name}")
        return redirect('student_list')

    return HttpResponseForbidden()


# Student-specific views
@role_required('student')
def my_fees(request):
    """View for students to see their own fee information"""
    from Management.models import FeeCollection, FeeStructure
    from django.db.models import Sum
    
    # Get the current student's record
    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        messages.error(request, "Student record not found. Please contact administration.")
        return redirect('dashboard')
    
    # Get fee collections for this student
    fee_collections = FeeCollection.objects.filter(student=student).order_by('-payment_date')
    
    # Calculate totals
    total_paid = fee_collections.aggregate(total=Sum('amount_paid'))['total'] or 0
    
    # Get pending fees (fee structures for student's class that haven't been fully paid)
    fee_structures = FeeStructure.objects.filter(
        class_name=student.student_class,
        is_active=True
    )
    
    context = {
        'student': student,
        'fee_collections': fee_collections,
        'fee_structures': fee_structures,
        'total_paid': total_paid,
    }
    return render(request, 'student/my-fees.html', context)


@role_required('student')
def exam_results(request):
    """View for students to see their exam results"""
    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        messages.error(request, "Student record not found. Please contact administration.")
        return redirect('dashboard')
    
    # Get actual exam results from database
    from Student.models import Result
    
    results = Result.objects.filter(student=student).select_related('exam', 'subject').order_by('-exam__start_date', 'subject__name')
    
    # Format results for template
    exam_results = []
    for result in results:
        exam_results.append({
            'exam_name': result.exam.name,
            'exam_type': result.exam.get_exam_type_display(),
            'subject': result.subject.name,
            'marks_obtained': result.marks_obtained,
            'total_marks': result.total_marks,
            'percentage': result.percentage,
            'grade': result.grade,
            'date': result.exam.start_date,
            'remarks': result.remarks,
        })
    
    context = {
        'student': student,
        'exam_results': exam_results,
    }
    return render(request, 'student/exam-results.html', context)


@role_required('student')
def time_table(request):
    """View for students to see their class timetable"""
    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        messages.error(request, "Student record not found. Please contact administration.")
        return redirect('dashboard')
    
    # Sample timetable data (you can replace with actual model data)
    timetable = {
        'Monday': [
            {'time': '9:00-10:00', 'subject': 'Mathematics', 'teacher': 'Mr. Smith', 'room': 'Room 101'},
            {'time': '10:00-11:00', 'subject': 'English', 'teacher': 'Ms. Johnson', 'room': 'Room 102'},
            {'time': '11:30-12:30', 'subject': 'Science', 'teacher': 'Dr. Brown', 'room': 'Lab 1'},
            {'time': '1:30-2:30', 'subject': 'History', 'teacher': 'Mr. Davis', 'room': 'Room 103'},
        ],
        'Tuesday': [
            {'time': '9:00-10:00', 'subject': 'Science', 'teacher': 'Dr. Brown', 'room': 'Lab 1'},
            {'time': '10:00-11:00', 'subject': 'Mathematics', 'teacher': 'Mr. Smith', 'room': 'Room 101'},
            {'time': '11:30-12:30', 'subject': 'Physical Education', 'teacher': 'Coach Wilson', 'room': 'Gym'},
            {'time': '1:30-2:30', 'subject': 'Art', 'teacher': 'Ms. Taylor', 'room': 'Art Room'},
        ],
        'Wednesday': [
            {'time': '9:00-10:00', 'subject': 'English', 'teacher': 'Ms. Johnson', 'room': 'Room 102'},
            {'time': '10:00-11:00', 'subject': 'History', 'teacher': 'Mr. Davis', 'room': 'Room 103'},
            {'time': '11:30-12:30', 'subject': 'Mathematics', 'teacher': 'Mr. Smith', 'room': 'Room 101'},
            {'time': '1:30-2:30', 'subject': 'Computer Science', 'teacher': 'Mr. Lee', 'room': 'Computer Lab'},
        ],
        'Thursday': [
            {'time': '9:00-10:00', 'subject': 'Science', 'teacher': 'Dr. Brown', 'room': 'Lab 1'},
            {'time': '10:00-11:00', 'subject': 'English', 'teacher': 'Ms. Johnson', 'room': 'Room 102'},
            {'time': '11:30-12:30', 'subject': 'Geography', 'teacher': 'Ms. White', 'room': 'Room 104'},
            {'time': '1:30-2:30', 'subject': 'Music', 'teacher': 'Mr. Garcia', 'room': 'Music Room'},
        ],
        'Friday': [
            {'time': '9:00-10:00', 'subject': 'Mathematics', 'teacher': 'Mr. Smith', 'room': 'Room 101'},
            {'time': '10:00-11:00', 'subject': 'Science', 'teacher': 'Dr. Brown', 'room': 'Lab 1'},
            {'time': '11:30-12:30', 'subject': 'English', 'teacher': 'Ms. Johnson', 'room': 'Room 102'},
            {'time': '1:30-2:30', 'subject': 'Library Period', 'teacher': 'Librarian', 'room': 'Library'},
        ],
    }
    
    context = {
        'student': student,
        'timetable': timetable,
    }
    return render(request, 'student/time-table.html', context)


@role_required('student')
def library(request):
    """View for students to access library resources"""
    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        messages.error(request, "Student record not found. Please contact administration.")
        return redirect('dashboard')
    
    # Sample library data (you can replace with actual model data)
    borrowed_books = [
        {
            'title': 'Advanced Mathematics',
            'author': 'John Smith',
            'isbn': '978-0123456789',
            'borrowed_date': '2026-02-01',
            'due_date': '2026-03-01',
            'status': 'Borrowed'
        },
        {
            'title': 'English Literature',
            'author': 'Jane Doe',
            'isbn': '978-0987654321',
            'borrowed_date': '2026-02-10',
            'due_date': '2026-03-10',
            'status': 'Borrowed'
        },
    ]
    
    available_books = [
        {
            'title': 'Science Fundamentals',
            'author': 'Dr. Brown',
            'isbn': '978-0111222333',
            'category': 'Science',
            'status': 'Available'
        },
        {
            'title': 'World History',
            'author': 'Prof. Davis',
            'isbn': '978-0444555666',
            'category': 'History',
            'status': 'Available'
        },
        {
            'title': 'Computer Programming',
            'author': 'Tech Expert',
            'isbn': '978-0777888999',
            'category': 'Technology',
            'status': 'Available'
        },
    ]
    
    context = {
        'student': student,
        'borrowed_books': borrowed_books,
        'available_books': available_books,
    }
    return render(request, 'student/library.html', context)