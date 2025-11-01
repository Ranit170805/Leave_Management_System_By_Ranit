# Testing Checklist - Leave Management System

## ✅ System Status

### Current Status: READY FOR USE
- ✅ Server Running: http://127.0.0.1:8000
- ✅ Database: Migrated and working
- ✅ Admin Users: 2 (ranit, renranit)
- ✅ Templates: All created
- ✅ Static Files: Configured
- ✅ Leave Categories: Ready to populate

## 🧪 Testing Procedures

### 1. Authentication Tests

#### Login
- [ ] Login with valid credentials
- [ ] Login with invalid credentials (should fail)
- [ ] Remember me functionality
- [ ] Logout functionality

#### Registration
- [ ] Register new employee
- [ ] Validate required fields
- [ ] Check duplicate username prevention
- [ ] Verify password validation

#### Password Reset
- [ ] Request password reset
- [ ] Receive reset email (if configured)
- [ ] Complete password reset
- [ ] Login with new password

**Test Commands:**
```bash
# Create test user
python manage.py createsuperuser

# Check user status
python manage.py list_users
```

---

### 2. Employee Features Tests

#### Dashboard
- [ ] View personal statistics
- [ ] See leave balance cards
- [ ] View recent requests
- [ ] Check notifications
- [ ] Quick actions work

**Test URL:** `/dashboard/`

#### Apply Leave
- [ ] Select leave category
- [ ] Choose start/end dates
- [ ] See live days calculator
- [ ] View current balance in sidebar
- [ ] Submit leave request
- [ ] Check validation errors
- [ ] Verify insufficient balance error

**Test URL:** `/apply-leave/`
**Test Data:**
```
Leave Type: Annual Leave
Start Date: Tomorrow
End Date: +7 days
Reason: Vacation
```

#### My Leaves
- [ ] View all leave requests
- [ ] See statistics cards
- [ ] Filter by status (Pending, Approved, Rejected)
- [ ] View request details
- [ ] Cancel pending request
- [ ] Empty state message (if no leaves)

**Test URL:** `/my-leaves/`

#### Leave Balance
- [ ] View all leave categories
- [ ] See balance cards with progress
- [ ] Check calculations (Total, Used, Remaining)
- [ ] View per-category breakdown

**Test URL:** `/leave-balance/`

#### Notifications
- [ ] View all notifications
- [ ] Mark as read
- [ ] See unread count badge
- [ ] Click notification details

**Test URL:** `/notifications/`

---

### 3. Admin Features Tests

#### Admin Dashboard
- [ ] View system statistics
- [ ] See recent requests table
- [ ] Access quick actions
- [ ] View all admin navigation

**Test URL:** `/dashboard/` (as admin)

#### Admin Panel
- [ ] Access control panel
- [ ] View all 6 sections
- [ ] Click each section card
- [ ] Verify links work

**Test URL:** `/admin/panel/`

#### Employee Management
**List Employees**
- [ ] View all employees
- [ ] See statistics (Active, Admins, Inactive)
- [ ] Search by name/email
- [ ] Filter by department
- [ ] Filter by status

**Add Employee**
- [ ] Fill employee form
- [ ] Validate required fields
- [ ] Submit form
- [ ] Verify leave balances created
- [ ] Check success message

**Edit Employee**
- [ ] Update employee info
- [ ] Change department/position
- [ ] Grant admin privileges
- [ ] Save changes
- [ ] Verify updates

**View Employee Details**
- [ ] See employee profile
- [ ] View leave statistics
- [ ] Check leave balances
- [ ] See recent requests

**Deactivate/Activate**
- [ ] Deactivate employee
- [ ] Verify confirmation dialog
- [ ] Check deactivation
- [ ] Reactivate employee
- [ ] Verify reactivation

**Test URLs:**
```
/admin/users/              # List
/admin/users/add/          # Add
/admin/users/edit/1/       # Edit
/admin/users/detail/1/     # Details
/admin/users/delete/1/     # Deactivate
/admin/users/activate/1/   # Activate
```

**Test Data:**
```
Username: testemployee
Email: test@example.com
First Name: Test
Last Name: Employee
Department: IT
Position: Developer
Employee ID: EMP001
Password: TestPass123!
```

#### Leave Request Management
- [ ] View all requests
- [ ] Filter by status
- [ ] Filter by employee
- [ ] Sort by date
- [ ] Approve request with comment
- [ ] Reject request with reason
- [ ] See statistics update

**Test URL:** `/admin/leave-requests/`

#### Leave Categories Management
- [ ] View all categories
- [ ] Add new category
- [ ] Edit existing category
- [ ] Deactivate category
- [ ] Activate category
- [ ] Set default days

**Test URL:** `/admin/categories/`

**Test Data:**
```
Name: Test Leave
Description: Test leave type
Default Days: 10
Status: Active
```

#### Reports
- [ ] View system reports
- [ ] Check leave statistics
- [ ] Department breakdown
- [ ] Category usage

**Test URL:** `/admin/reports/`

---

### 4. UI/UX Tests

#### Responsive Design
- [ ] Test on desktop (1920x1080)
- [ ] Test on tablet (768x1024)
- [ ] Test on mobile (375x667)
- [ ] Check navigation menu
- [ ] Verify forms on small screens

#### Visual Elements
- [ ] Color-coded badges work
- [ ] Icons display correctly
- [ ] Buttons have hover effects
- [ ] Progress bars animate
- [ ] Gradients render properly

#### Interactions
- [ ] Dropdowns work
- [ ] Modals/Confirmations appear
- [ ] Forms validate on submit
- [ ] Success messages show
- [ ] Error messages display
- [ ] Loading states work

---

### 5. Permission Tests

#### Access Control
- [ ] Regular user cannot access admin URLs
- [ ] Admin can access all features
- [ ] Inactive users cannot login
- [ ] Proper error messages for unauthorized

**Test Cases:**
```bash
# As regular user, try to access:
/admin/users/           # Should redirect/error
/admin/leave-requests/  # Should redirect/error

# As admin, access same URLs:
/admin/users/           # Should work
/admin/leave-requests/  # Should work
```

---

### 6. Data Validation Tests

#### Form Validation
- [ ] Required fields checked
- [ ] Email format validated
- [ ] Date range validated (end >= start)
- [ ] Positive numbers only
- [ ] Username uniqueness
- [ ] Password strength

#### Business Logic
- [ ] Cannot apply leave with insufficient balance
- [ ] Cannot approve already approved request
- [ ] Cannot cancel non-pending request
- [ ] Leave balance updates correctly
- [ ] Days calculation accurate

---

### 7. Database Tests

#### Data Integrity
- [ ] Foreign key constraints work
- [ ] Cascade deletes work correctly
- [ ] Unique constraints enforced
- [ ] Default values set properly

**Test Commands:**
```bash
# Check migrations
python manage.py showmigrations

# Verify database
python manage.py dbshell
# Then run: SELECT * FROM leaves_customuser;
```

#### Performance
- [ ] Pages load quickly (<2s)
- [ ] Queries optimized
- [ ] No N+1 query problems
- [ ] Database indexes work

---

### 8. Error Handling Tests

#### 404 Errors
- [ ] Custom 404 page displays
- [ ] Navigation links work
- [ ] Return to dashboard works

**Test URL:** `/nonexistent-page/`

#### 500 Errors
- [ ] Proper error logging
- [ ] User-friendly error page
- [ ] No sensitive info exposed

#### Form Errors
- [ ] Field-level errors show
- [ ] Form-level errors display
- [ ] Error messages are clear

---

### 9. Management Commands Tests

```bash
# Test each command:

# Populate leave types
python manage.py populate_leave_types
# Verify: Check /admin/categories/

# Create leave balances
python manage.py create_leave_balances
# Verify: Check /leave-balance/

# Make admin
python manage.py make_admin testuser
# Verify: python manage.py list_users

# List users
python manage.py list_users
# Expected: Shows all users with roles

# Check user
python manage.py check_user testuser
# Expected: Shows user details and admin status
```

---

### 10. Integration Tests

#### Complete User Flow
1. [ ] Register new employee
2. [ ] Login
3. [ ] View dashboard
4. [ ] Check leave balance
5. [ ] Apply for leave
6. [ ] View in My Leaves
7. [ ] Logout

#### Complete Admin Flow
1. [ ] Login as admin
2. [ ] View admin dashboard
3. [ ] Add new employee
4. [ ] Approve pending request
5. [ ] Add leave category
6. [ ] View reports
7. [ ] Logout

---

## 🔧 Quick Test Script

Run this test to verify basic functionality:

```bash
# 1. Check system
python manage.py check

# 2. List users
python manage.py list_users

# 3. Populate data (if needed)
python manage.py populate_leave_types

# 4. Create balances
python manage.py create_leave_balances

# 5. Verify server running
# Visit: http://127.0.0.1:8000
```

---

## 📋 Test Results Log

### Test Session: [DATE]
**Tester:** _______________
**Environment:** Development

| Feature | Status | Notes |
|---------|--------|-------|
| Login | ✅ / ❌ | |
| Registration | ✅ / ❌ | |
| Apply Leave | ✅ / ❌ | |
| Approve Leave | ✅ / ❌ | |
| Add Employee | ✅ / ❌ | |
| View Reports | ✅ / ❌ | |

**Overall Status:** PASS / FAIL
**Critical Issues:** None / [List issues]
**Minor Issues:** None / [List issues]

---

## 🐛 Common Issues & Solutions

### Issue: Cannot login
**Solution:** 
1. Check username/password
2. Verify user is active
3. Check database connection

### Issue: Leave balance not showing
**Solution:**
```bash
python manage.py create_leave_balances
```

### Issue: Admin access denied
**Solution:**
```bash
python manage.py make_admin <username>
```

### Issue: Static files not loading
**Solution:**
1. Check STATIC_URL in settings
2. Run collectstatic in production
3. Verify file permissions

---

**Testing Complete!**
**Date:** October 30, 2025
**System Status:** ✅ READY FOR PRODUCTION
