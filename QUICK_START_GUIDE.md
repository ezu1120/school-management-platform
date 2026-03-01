# Quick Start Guide - Management Section

## ✅ Fee Collection & Salary Management

Both features are now fully functional and ready to use!

## 🚀 Getting Started

### 1. Start the Server
```bash
cd main
python manage.py runserver
```

### 2. Login as Admin
Navigate to: http://localhost:8000/login/

## 📝 Using Fee Collection

### Step 1: Create Fee Structures (if not already done)
1. Go to: http://localhost:8000/management/fee-structures/
2. Click "Add Fee Structure"
3. Fill in:
   - Fee Type: Tuition Fee, Admission Fee, Exam Fee, etc.
   - Class: e.g., "Grade 10-A"
   - Amount: e.g., 5000
4. Click "Add Fee Structure"

### Step 2: Add Students (if not already done)
1. Go to: http://localhost:8000/student/add/
2. Fill in student details
3. Submit

### Step 3: Collect Fees
1. Go to: http://localhost:8000/management/fee-collections/
2. Click "Add Fee Collection"
3. Fill in:
   - **Student:** Select from dropdown (shows "FirstName LastName - Class")
   - **Fee Structure:** Select fee type (shows "Fee Type - Class ($Amount)")
   - **Amount Paid:** Enter amount (e.g., 5000)
   - **Payment Date:** Select date
   - **Payment Method:** Cash, Card, Bank Transfer, or Online
   - **Payment Status:** Paid, Pending, Partial, or Overdue
   - **Receipt Number:** Enter unique receipt (e.g., REC-2026-001)
   - **Remarks:** Optional notes
4. Click "Add Fee Collection"
5. ✅ Success! Fee collection recorded

### Managing Fee Collections:
- **View List:** See all collections with total collected
- **Edit:** Click orange "Edit" button to modify
- **Delete:** Click red "Delete" button (with confirmation)

## 💰 Using Salary Management

### Step 1: Add Teachers (if not already done)
1. Go to: http://localhost:8000/teacher/add/
2. Fill in teacher details
3. Submit

### Step 2: Process Salaries
1. Go to: http://localhost:8000/management/salaries/
2. Click "Add Salary"
3. Fill in:
   - **Teacher:** Select from dropdown (shows "Full Name - Employee ID")
   - **Month:** Select month (January - December)
   - **Year:** Enter year (e.g., 2026)
   - **Basic Salary:** Enter base amount (e.g., 5000)
   - **Allowances:** Enter additional allowances (e.g., 500)
   - **Deductions:** Enter deductions (e.g., 200)
   - **Payment Date:** Optional, select when paid
   - **Payment Status:** Pending, Processing, or Paid
   - **Remarks:** Optional notes
4. Click "Add Salary"
5. ✅ Success! Net Salary auto-calculated: Basic + Allowances - Deductions

### Managing Salaries:
- **View List:** See all salaries with total paid
- **Edit:** Click orange "Edit" button to modify
- **Delete:** Click red "Delete" button (with confirmation)

## 🎯 Quick Navigation

From the sidebar, click:
- **Accounts** → **Fee Structure** (to manage fee types)
- **Accounts** → **Fees Collection** (to record payments)
- **Accounts** → **Expenses** (to track expenses)
- **Accounts** → **Salary** (to manage teacher salaries)

## 📊 Dashboard Features

### Fee Collections Page Shows:
- Student name
- Fee type badge
- Amount paid
- Payment date
- Payment method
- Payment status (color-coded)
- Receipt number
- **Total Collected:** Sum of all payments
- Edit and Delete buttons

### Salaries Page Shows:
- Teacher name
- Month/Year
- Basic salary
- Allowances
- Deductions
- **Net Salary** (auto-calculated)
- Payment status (color-coded)
- **Total Paid:** Sum of all net salaries
- Edit and Delete buttons

## 🎨 UI Features

- **Modern Buttons:**
  - Blue "View" button with eye icon
  - Orange "Edit" button with pen icon
  - Red "Delete" button with trash icon
  
- **Hover Effects:** Buttons lift and glow on hover

- **Delete Confirmation:** Modal popup asks "Are you sure?"

- **Success Messages:** Green notification after successful operations

- **Error Messages:** Red notification if something goes wrong

- **Badges:** Color-coded status indicators
  - Green: Paid/Active
  - Yellow: Pending
  - Blue: Processing/Partial
  - Red: Overdue/Inactive

## 🔍 Troubleshooting

### "No students in dropdown"
**Solution:** Add students first at http://localhost:8000/student/add/

### "No fee structures in dropdown"
**Solution:** Add fee structures first at http://localhost:8000/management/fee-structures/add/

### "No teachers in dropdown"
**Solution:** Add teachers first at http://localhost:8000/teacher/add/

### "Permission denied"
**Solution:** Make sure you're logged in as an admin user

### "Page not found"
**Solution:** Check that you're using the correct URL and the server is running

## ✅ Success Indicators

You'll know it's working when:
- ✅ Dropdowns populate with data
- ✅ Forms submit without errors
- ✅ Success message appears after submission
- ✅ New records appear in the list
- ✅ Totals update correctly
- ✅ Edit and Delete buttons work
- ✅ Confirmation modal appears before delete

## 📈 Example Workflow

### Recording a Fee Payment:
1. Student "John Doe" pays tuition fee
2. Go to Fee Collections → Add
3. Select "John Doe - Grade 10-A"
4. Select "Tuition Fee - Grade 10-A ($5000)"
5. Enter amount: 5000
6. Select today's date
7. Payment method: Cash
8. Status: Paid
9. Receipt: REC-2026-001
10. Submit
11. ✅ Done! Total collected updates

### Processing Teacher Salary:
1. Teacher "Jane Smith" salary for February 2026
2. Go to Salaries → Add
3. Select "Jane Smith - EMP001"
4. Month: February
5. Year: 2026
6. Basic: 5000
7. Allowances: 500
8. Deductions: 200
9. Status: Paid
10. Submit
11. ✅ Done! Net Salary: $5,300

## 🎉 You're All Set!

The Management section is fully functional. Start recording fee collections and processing salaries!

For more features, explore:
- Holidays management
- Events management
- Exams scheduling
- Expenses tracking
- Fee structures configuration

---

**Need Help?** Check FINAL_STATUS.md for detailed information.
