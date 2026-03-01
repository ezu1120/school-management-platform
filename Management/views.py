from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponseForbidden
from .models import Holiday, Event, FeeStructure, FeeCollection, Expense, Salary, Exam
from Student.models import Student
from Teacher.models import Teacher
from Dashboard.decorators import role_required
from Dashboard.utils import create_notification
from datetime import datetime


# Holiday Views
@role_required('admin')
def holiday_list(request):
    holidays = Holiday.objects.all().order_by('-date')
    context = {'holidays': holidays}
    return render(request, 'management/holidays.html', context)


@role_required('admin')
def add_holiday(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        date = request.POST.get('date')
        description = request.POST.get('description', '').strip()
        is_active = request.POST.get('is_active') == 'on'
        
        if not all([name, date]):
            messages.error(request, 'Name and date are required.')
            return render(request, 'management/add-holiday.html')
        
        try:
            holiday = Holiday.objects.create(
                name=name,
                date=date,
                description=description,
                is_active=is_active
            )
            create_notification(request.user, f"Added Holiday: {holiday.name}")
            messages.success(request, f"Holiday '{holiday.name}' added successfully!")
            return redirect('holiday_list')
        except Exception as e:
            messages.error(request, f"Error adding holiday: {str(e)}")
    
    return render(request, 'management/add-holiday.html')


@role_required('admin')
def edit_holiday(request, slug):
    holiday = get_object_or_404(Holiday, slug=slug)
    
    if request.method == 'POST':
        holiday.name = request.POST.get('name', '').strip()
        holiday.date = request.POST.get('date')
        holiday.description = request.POST.get('description', '').strip()
        holiday.is_active = request.POST.get('is_active') == 'on'
        
        try:
            holiday.save()
            create_notification(request.user, f"Updated Holiday: {holiday.name}")
            messages.success(request, f"Holiday '{holiday.name}' updated successfully!")
            return redirect('holiday_list')
        except Exception as e:
            messages.error(request, f"Error updating holiday: {str(e)}")
    
    context = {'holiday': holiday}
    return render(request, 'management/edit-holiday.html', context)


@role_required('admin')
def delete_holiday(request, slug):
    if request.method == 'POST':
        holiday = get_object_or_404(Holiday, slug=slug)
        holiday_name = holiday.name
        holiday.delete()
        create_notification(request.user, f"Deleted Holiday: {holiday_name}")
        messages.success(request, f"Holiday '{holiday_name}' deleted successfully!")
        return redirect('holiday_list')
    return HttpResponseForbidden()


# Event Views
@role_required('admin', 'teacher')
def event_list(request):
    events = Event.objects.all().order_by('-start_date')
    context = {'events': events}
    return render(request, 'management/events.html', context)


@role_required('admin')
def add_event(request):
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        event_type = request.POST.get('event_type')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        location = request.POST.get('location', '').strip()
        description = request.POST.get('description', '').strip()
        is_active = request.POST.get('is_active') == 'on'
        
        if not all([title, event_type, start_date, end_date, location]):
            messages.error(request, 'All required fields must be filled.')
            return render(request, 'management/add-event.html')
        
        try:
            event = Event.objects.create(
                title=title,
                event_type=event_type,
                start_date=start_date,
                end_date=end_date,
                location=location,
                description=description,
                is_active=is_active
            )
            create_notification(request.user, f"Added Event: {event.title}")
            messages.success(request, f"Event '{event.title}' added successfully!")
            return redirect('event_list')
        except Exception as e:
            messages.error(request, f"Error adding event: {str(e)}")
    
    return render(request, 'management/add-event.html')


@role_required('admin')
def edit_event(request, slug):
    event = get_object_or_404(Event, slug=slug)
    
    if request.method == 'POST':
        event.title = request.POST.get('title', '').strip()
        event.event_type = request.POST.get('event_type')
        event.start_date = request.POST.get('start_date')
        event.end_date = request.POST.get('end_date')
        event.location = request.POST.get('location', '').strip()
        event.description = request.POST.get('description', '').strip()
        event.is_active = request.POST.get('is_active') == 'on'
        
        try:
            event.save()
            create_notification(request.user, f"Updated Event: {event.title}")
            messages.success(request, f"Event '{event.title}' updated successfully!")
            return redirect('event_list')
        except Exception as e:
            messages.error(request, f"Error updating event: {str(e)}")
    
    context = {'event': event}
    return render(request, 'management/edit-event.html', context)


@role_required('admin')
def delete_event(request, slug):
    if request.method == 'POST':
        event = get_object_or_404(Event, slug=slug)
        event_title = event.title
        event.delete()
        create_notification(request.user, f"Deleted Event: {event_title}")
        messages.success(request, f"Event '{event_title}' deleted successfully!")
        return redirect('event_list')
    return HttpResponseForbidden()


# Exam Views
@role_required('admin', 'teacher')
def exam_list(request):
    exams = Exam.objects.all().order_by('-start_date')
    context = {'exams': exams}
    return render(request, 'management/exams.html', context)


@role_required('admin')
def add_exam(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        exam_type = request.POST.get('exam_type')
        class_name = request.POST.get('class_name', '').strip()
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        description = request.POST.get('description', '').strip()
        is_active = request.POST.get('is_active') == 'on'
        
        if not all([name, exam_type, class_name, start_date, end_date]):
            messages.error(request, 'All required fields must be filled.')
            return render(request, 'management/add-exam.html')
        
        try:
            exam = Exam.objects.create(
                name=name,
                exam_type=exam_type,
                class_name=class_name,
                start_date=start_date,
                end_date=end_date,
                description=description,
                is_active=is_active
            )
            create_notification(request.user, f"Added Exam: {exam.name}")
            messages.success(request, f"Exam '{exam.name}' added successfully!")
            return redirect('exam_list')
        except Exception as e:
            messages.error(request, f"Error adding exam: {str(e)}")
    
    return render(request, 'management/add-exam.html')


@role_required('admin')
def edit_exam(request, slug):
    exam = get_object_or_404(Exam, slug=slug)
    
    if request.method == 'POST':
        exam.name = request.POST.get('name', '').strip()
        exam.exam_type = request.POST.get('exam_type')
        exam.class_name = request.POST.get('class_name', '').strip()
        exam.start_date = request.POST.get('start_date')
        exam.end_date = request.POST.get('end_date')
        exam.description = request.POST.get('description', '').strip()
        exam.is_active = request.POST.get('is_active') == 'on'
        
        try:
            exam.save()
            create_notification(request.user, f"Updated Exam: {exam.name}")
            messages.success(request, f"Exam '{exam.name}' updated successfully!")
            return redirect('exam_list')
        except Exception as e:
            messages.error(request, f"Error updating exam: {str(e)}")
    
    context = {'exam': exam}
    return render(request, 'management/edit-exam.html', context)


@role_required('admin')
def delete_exam(request, slug):
    if request.method == 'POST':
        exam = get_object_or_404(Exam, slug=slug)
        exam_name = exam.name
        exam.delete()
        create_notification(request.user, f"Deleted Exam: {exam_name}")
        messages.success(request, f"Exam '{exam_name}' deleted successfully!")
        return redirect('exam_list')
    return HttpResponseForbidden()


# Expense Views
@role_required('admin')
def expense_list(request):
    expenses = Expense.objects.all().order_by('-expense_date')
    total_expenses = sum(expense.amount for expense in expenses)
    context = {
        'expenses': expenses,
        'total_expenses': total_expenses
    }
    return render(request, 'management/expenses.html', context)


@role_required('admin')
def add_expense(request):
    if request.method == 'POST':
        category = request.POST.get('category')
        title = request.POST.get('title', '').strip()
        amount = request.POST.get('amount')
        expense_date = request.POST.get('expense_date')
        description = request.POST.get('description', '').strip()
        receipt_number = request.POST.get('receipt_number', '').strip()
        
        if not all([category, title, amount, expense_date]):
            messages.error(request, 'All required fields must be filled.')
            return render(request, 'management/add-expense.html')
        
        try:
            expense = Expense.objects.create(
                category=category,
                title=title,
                amount=amount,
                expense_date=expense_date,
                description=description,
                receipt_number=receipt_number,
                created_by=request.user
            )
            create_notification(request.user, f"Added Expense: {expense.title} - ${expense.amount}")
            messages.success(request, f"Expense '{expense.title}' added successfully!")
            return redirect('expense_list')
        except Exception as e:
            messages.error(request, f"Error adding expense: {str(e)}")
    
    return render(request, 'management/add-expense.html')


@role_required('admin')
def edit_expense(request, slug):
    expense = get_object_or_404(Expense, slug=slug)
    
    if request.method == 'POST':
        expense.category = request.POST.get('category')
        expense.title = request.POST.get('title', '').strip()
        expense.amount = request.POST.get('amount')
        expense.expense_date = request.POST.get('expense_date')
        expense.description = request.POST.get('description', '').strip()
        expense.receipt_number = request.POST.get('receipt_number', '').strip()
        
        try:
            expense.save()
            create_notification(request.user, f"Updated Expense: {expense.title}")
            messages.success(request, f"Expense '{expense.title}' updated successfully!")
            return redirect('expense_list')
        except Exception as e:
            messages.error(request, f"Error updating expense: {str(e)}")
    
    context = {'expense': expense}
    return render(request, 'management/edit-expense.html', context)


@role_required('admin')
def delete_expense(request, slug):
    if request.method == 'POST':
        expense = get_object_or_404(Expense, slug=slug)
        expense_title = expense.title
        expense.delete()
        create_notification(request.user, f"Deleted Expense: {expense_title}")
        messages.success(request, f"Expense '{expense_title}' deleted successfully!")
        return redirect('expense_list')
    return HttpResponseForbidden()


# Fee Structure Views
@role_required('admin')
def fee_structure_list(request):
    fee_structures = FeeStructure.objects.all().order_by('class_name', 'fee_type')
    context = {'fee_structures': fee_structures}
    return render(request, 'management/fee-structures.html', context)


@role_required('admin')
def add_fee_structure(request):
    if request.method == 'POST':
        fee_type = request.POST.get('fee_type')
        class_name = request.POST.get('class_name', '').strip()
        amount = request.POST.get('amount')
        description = request.POST.get('description', '').strip()
        is_active = request.POST.get('is_active') == 'on'
        
        if not all([fee_type, class_name, amount]):
            messages.error(request, 'All required fields must be filled.')
            return render(request, 'management/add-fee-structure.html')
        
        try:
            fee_structure = FeeStructure.objects.create(
                fee_type=fee_type,
                class_name=class_name,
                amount=amount,
                description=description,
                is_active=is_active
            )
            create_notification(request.user, f"Added Fee Structure: {fee_structure.get_fee_type_display()} - {fee_structure.class_name}")
            messages.success(request, f"Fee Structure added successfully!")
            return redirect('fee_structure_list')
        except Exception as e:
            messages.error(request, f"Error adding fee structure: {str(e)}")
    
    return render(request, 'management/add-fee-structure.html')


@role_required('admin')
def edit_fee_structure(request, slug):
    fee_structure = get_object_or_404(FeeStructure, slug=slug)
    
    if request.method == 'POST':
        fee_structure.fee_type = request.POST.get('fee_type')
        fee_structure.class_name = request.POST.get('class_name', '').strip()
        fee_structure.amount = request.POST.get('amount')
        fee_structure.description = request.POST.get('description', '').strip()
        fee_structure.is_active = request.POST.get('is_active') == 'on'
        
        try:
            fee_structure.save()
            create_notification(request.user, f"Updated Fee Structure: {fee_structure.get_fee_type_display()}")
            messages.success(request, f"Fee Structure updated successfully!")
            return redirect('fee_structure_list')
        except Exception as e:
            messages.error(request, f"Error updating fee structure: {str(e)}")
    
    context = {'fee_structure': fee_structure}
    return render(request, 'management/edit-fee-structure.html', context)


@role_required('admin')
def delete_fee_structure(request, slug):
    if request.method == 'POST':
        fee_structure = get_object_or_404(FeeStructure, slug=slug)
        fee_name = f"{fee_structure.get_fee_type_display()} - {fee_structure.class_name}"
        fee_structure.delete()
        create_notification(request.user, f"Deleted Fee Structure: {fee_name}")
        messages.success(request, f"Fee Structure deleted successfully!")
        return redirect('fee_structure_list')
    return HttpResponseForbidden()


# Fee Collection Views
@role_required('admin')
def fee_collection_list(request):
    fee_collections = FeeCollection.objects.all().order_by('-payment_date')
    total_collected = sum(fc.amount_paid for fc in fee_collections)
    context = {
        'fee_collections': fee_collections,
        'total_collected': total_collected
    }
    return render(request, 'management/fee-collections.html', context)


@role_required('admin')
def add_fee_collection(request):
    students = Student.objects.all()
    fee_structures = FeeStructure.objects.filter(is_active=True)
    
    if request.method == 'POST':
        student_id = request.POST.get('student')
        fee_structure_id = request.POST.get('fee_structure')
        amount_paid = request.POST.get('amount_paid')
        payment_date = request.POST.get('payment_date')
        payment_method = request.POST.get('payment_method')
        payment_status = request.POST.get('payment_status')
        receipt_number = request.POST.get('receipt_number', '').strip()
        remarks = request.POST.get('remarks', '').strip()
        
        if not all([student_id, fee_structure_id, amount_paid, payment_date, payment_method, receipt_number]):
            messages.error(request, 'All required fields must be filled.')
            context = {'students': students, 'fee_structures': fee_structures}
            return render(request, 'management/add-fee-collection.html', context)
        
        try:
            student = Student.objects.get(id=student_id)
            fee_structure = FeeStructure.objects.get(id=fee_structure_id)
            
            fee_collection = FeeCollection.objects.create(
                student=student,
                fee_structure=fee_structure,
                amount_paid=amount_paid,
                payment_date=payment_date,
                payment_method=payment_method,
                payment_status=payment_status,
                receipt_number=receipt_number,
                remarks=remarks,
                created_by=request.user
            )
            create_notification(request.user, f"Added Fee Collection: {student.first_name} {student.last_name} - ${amount_paid}")
            messages.success(request, f"Fee Collection added successfully!")
            return redirect('fee_collection_list')
        except Exception as e:
            messages.error(request, f"Error adding fee collection: {str(e)}")
    
    context = {'students': students, 'fee_structures': fee_structures}
    return render(request, 'management/add-fee-collection.html', context)


@role_required('admin')
def edit_fee_collection(request, slug):
    fee_collection = get_object_or_404(FeeCollection, slug=slug)
    students = Student.objects.all()
    fee_structures = FeeStructure.objects.filter(is_active=True)
    
    if request.method == 'POST':
        student_id = request.POST.get('student')
        fee_structure_id = request.POST.get('fee_structure')
        
        fee_collection.student = Student.objects.get(id=student_id)
        fee_collection.fee_structure = FeeStructure.objects.get(id=fee_structure_id)
        fee_collection.amount_paid = request.POST.get('amount_paid')
        fee_collection.payment_date = request.POST.get('payment_date')
        fee_collection.payment_method = request.POST.get('payment_method')
        fee_collection.payment_status = request.POST.get('payment_status')
        fee_collection.receipt_number = request.POST.get('receipt_number', '').strip()
        fee_collection.remarks = request.POST.get('remarks', '').strip()
        
        try:
            fee_collection.save()
            create_notification(request.user, f"Updated Fee Collection: {fee_collection.receipt_number}")
            messages.success(request, f"Fee Collection updated successfully!")
            return redirect('fee_collection_list')
        except Exception as e:
            messages.error(request, f"Error updating fee collection: {str(e)}")
    
    context = {
        'fee_collection': fee_collection,
        'students': students,
        'fee_structures': fee_structures
    }
    return render(request, 'management/edit-fee-collection.html', context)


@role_required('admin')
def delete_fee_collection(request, slug):
    if request.method == 'POST':
        fee_collection = get_object_or_404(FeeCollection, slug=slug)
        receipt_number = fee_collection.receipt_number
        fee_collection.delete()
        create_notification(request.user, f"Deleted Fee Collection: {receipt_number}")
        messages.success(request, f"Fee Collection deleted successfully!")
        return redirect('fee_collection_list')
    return HttpResponseForbidden()


# Salary Views
@role_required('admin')
def salary_list(request):
    salaries = Salary.objects.all().order_by('-year', '-month')
    total_salaries = sum(salary.net_salary for salary in salaries)
    context = {
        'salaries': salaries,
        'total_salaries': total_salaries
    }
    return render(request, 'management/salaries.html', context)


@role_required('admin')
def add_salary(request):
    teachers = Teacher.objects.all()
    
    if request.method == 'POST':
        teacher_id = request.POST.get('teacher')
        month = request.POST.get('month')
        year = request.POST.get('year')
        basic_salary = request.POST.get('basic_salary')
        allowances = request.POST.get('allowances', '0')
        deductions = request.POST.get('deductions', '0')
        payment_date = request.POST.get('payment_date')
        payment_status = request.POST.get('payment_status')
        remarks = request.POST.get('remarks', '').strip()
        
        if not all([teacher_id, month, year, basic_salary]):
            messages.error(request, 'All required fields must be filled.')
            context = {'teachers': teachers}
            return render(request, 'management/add-salary.html', context)
        
        try:
            from decimal import Decimal
            
            teacher = Teacher.objects.get(id=teacher_id)
            
            # Check if salary already exists for this teacher/month/year
            if Salary.objects.filter(teacher=teacher, month=month, year=year).exists():
                messages.error(request, f'Salary record already exists for {teacher.full_name} - {month} {year}. Please edit the existing record instead.')
                context = {'teachers': teachers}
                return render(request, 'management/add-salary.html', context)
            
            # Convert string values to Decimal
            basic_salary_decimal = Decimal(basic_salary)
            allowances_decimal = Decimal(allowances) if allowances else Decimal('0')
            deductions_decimal = Decimal(deductions) if deductions else Decimal('0')
            
            salary = Salary.objects.create(
                teacher=teacher,
                month=month,
                year=int(year),
                basic_salary=basic_salary_decimal,
                allowances=allowances_decimal,
                deductions=deductions_decimal,
                payment_date=payment_date if payment_date else None,
                payment_status=payment_status,
                remarks=remarks,
                created_by=request.user
            )
            create_notification(request.user, f"Added Salary: {teacher.full_name} - {month} {year}")
            messages.success(request, f"Salary record added successfully!")
            return redirect('salary_list')
        except Teacher.DoesNotExist:
            messages.error(request, 'Selected teacher does not exist.')
        except ValueError as e:
            messages.error(request, 'Please enter valid numeric values for salary amounts.')
        except Exception as e:
            messages.error(request, f"Error adding salary: {str(e)}")
    
    context = {'teachers': teachers}
    return render(request, 'management/add-salary.html', context)


@role_required('admin')
def edit_salary(request, slug):
    salary = get_object_or_404(Salary, slug=slug)
    teachers = Teacher.objects.all()
    
    if request.method == 'POST':
        teacher_id = request.POST.get('teacher')
        month = request.POST.get('month')
        year = request.POST.get('year')
        
        try:
            from decimal import Decimal
            
            teacher = Teacher.objects.get(id=teacher_id)
            
            # Check if another salary record exists with the same teacher/month/year (excluding current record)
            existing_salary = Salary.objects.filter(teacher=teacher, month=month, year=year).exclude(id=salary.id)
            if existing_salary.exists():
                messages.error(request, f'Salary record already exists for {teacher.full_name} - {month} {year}. Cannot have duplicate records.')
                context = {'salary': salary, 'teachers': teachers}
                return render(request, 'management/edit-salary.html', context)
            
            # Get form values
            basic_salary = request.POST.get('basic_salary')
            allowances = request.POST.get('allowances', '0')
            deductions = request.POST.get('deductions', '0')
            
            # Convert string values to Decimal
            basic_salary_decimal = Decimal(basic_salary)
            allowances_decimal = Decimal(allowances) if allowances else Decimal('0')
            deductions_decimal = Decimal(deductions) if deductions else Decimal('0')
            
            salary.teacher = teacher
            salary.month = month
            salary.year = int(year)
            salary.basic_salary = basic_salary_decimal
            salary.allowances = allowances_decimal
            salary.deductions = deductions_decimal
            salary.payment_date = request.POST.get('payment_date') if request.POST.get('payment_date') else None
            salary.payment_status = request.POST.get('payment_status')
            salary.remarks = request.POST.get('remarks', '').strip()
            
            salary.save()
            create_notification(request.user, f"Updated Salary: {salary.teacher.full_name} - {salary.month} {salary.year}")
            messages.success(request, f"Salary record updated successfully!")
            return redirect('salary_list')
        except Teacher.DoesNotExist:
            messages.error(request, 'Selected teacher does not exist.')
        except ValueError as e:
            messages.error(request, 'Please enter valid numeric values for salary amounts.')
        except Exception as e:
            messages.error(request, f"Error updating salary: {str(e)}")
    
    context = {
        'salary': salary,
        'teachers': teachers
    }
    return render(request, 'management/edit-salary.html', context)


@role_required('admin')
def delete_salary(request, slug):
    if request.method == 'POST':
        salary = get_object_or_404(Salary, slug=slug)
        salary_info = f"{salary.teacher.full_name} - {salary.month} {salary.year}"
        salary.delete()
        create_notification(request.user, f"Deleted Salary: {salary_info}")
        messages.success(request, f"Salary record deleted successfully!")
        return redirect('salary_list')
    return HttpResponseForbidden()
