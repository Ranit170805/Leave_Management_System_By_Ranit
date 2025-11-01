# Quick Start Guide - Leave Management System

## 🚀 Getting Started in 5 Minutes

### Prerequisites Checklist
- ✅ Python 3.14 installed
- ✅ Django 4.2.25 installed
- ✅ Database migrated
- ✅ Server running on http://127.0.0.1:8000

---

## 📝 Step-by-Step Setup

### 1. Initial Setup (One-Time)

```bash
# Navigate to project directory
cd c:\Users\serey.phem\Desktop\leave_management

# Verify migrations
python manage.py showmigrations

# If not migrated, run:
python manage.py migrate
```

### 2. Populate Default Data

```bash
# Create default leave types
python manage.py populate_leave_types

# Create leave balances for existing users
python manage.py create_leave_balances
```

**Expected Output:**
```
✓ Created: Annual Leave
✓ Created: Sick Leave
✓ Created: Casual Leave
... (8 leave types total)
```

### 3. Create Admin User

```bash
# Make existing user an admin
python manage.py make_admin ranit

# Or check who is admin already
python manage.py list_users
```

### 4. Start the Server

```bash
# Start development server
python manage.py runserver

# Server will start at: http://127.0.0.1:8000
```

---

## 👤 Access the System

### For Regular Employees

**Login URL:** http://127.0.0.1:8000

**Test Credentials:**
- Username: `renranit` (or any employee)
- Password: [your password]

**What You Can Do:**
1. View dashboard with statistics
2. Apply for leave
3. Check leave balance
4. View leave history
5. Cancel pending requests

### For Administrators

**Login URL:** http://127.0.0.1:8000

**Admin Credentials:**
- Username: `ranit` or `renranit`
- Password: [your password]

**What You Can Do:**
1. All employee features +
2. Manage employees (add, edit, delete)
3. Approve/reject leave requests
4. Manage leave categories
5. View system reports
6. Access admin control panel

**Admin Panel:** http://127.0.0.1:8000/admin/panel/

---

## 🎯 Common Tasks

### Task 1: Add a New Employee

**Method 1: Via Admin Interface**
1. Login as admin
2. Click "Users" in navigation
3. Click "Add New Employee"
4. Fill in the form:
   - Username (required)
   - Email (required)
   - First Name (required)
   - Last Name (required)
   - Department
   - Position
   - Employee ID
   - Password (required)
5. Click "Create Employee"

**Method 2: Via Registration Page**
1. Go to http://127.0.0.1:8000/register/
2. Fill in registration form
3. Submit
4. Admin can then grant admin privileges if needed

### Task 2: Apply for Leave

1. Login as employee
2. Click "Apply Leave" or go to `/apply-leave/`
3. Select leave type
4. Choose start and end dates
5. Enter reason
6. Click "Submit Leave Request"
7. View in "My Leaves"

### Task 3: Approve Leave Request

1. Login as admin
2. Click "All Requests"
3. Find the request
4. Click "Approve" or "Reject"
5. Add optional comment
6. Submit decision

### Task 4: Create Leave Category

1. Login as admin
2. Go to "Categories"
3. Fill in form:
   - Name (e.g., "Maternity Leave")
   - Description
   - Default Days
4. Click "Add Category"

### Task 5: View Reports

1. Login as admin
2. Click "Reports" in navigation
3. View system statistics
4. Filter by criteria

---

## 🔑 Important URLs

### Public URLs
| Page | URL |
|------|-----|
| Login | http://127.0.0.1:8000/ |
| Register | http://127.0.0.1:8000/register/ |
| Password Reset | http://127.0.0.1:8000/password-reset/ |

### Employee URLs
| Feature | URL |
|---------|-----|
| Dashboard | http://127.0.0.1:8000/dashboard/ |
| Apply Leave | http://127.0.0.1:8000/apply-leave/ |
| My Leaves | http://127.0.0.1:8000/my-leaves/ |
| Leave Balance | http://127.0.0.1:8000/leave-balance/ |
| Notifications | http://127.0.0.1:8000/notifications/ |

### Admin URLs
| Feature | URL |
|---------|-----|
| Admin Panel | http://127.0.0.1:8000/admin/panel/ |
| Manage Employees | http://127.0.0.1:8000/admin/users/ |
| Add Employee | http://127.0.0.1:8000/admin/users/add/ |
| Leave Requests | http://127.0.0.1:8000/admin/leave-requests/ |
| Leave Categories | http://127.0.0.1:8000/admin/categories/ |
| Reports | http://127.0.0.1:8000/admin/reports/ |

---

## 🛠️ Useful Commands

### User Management
```bash
# List all users
python manage.py list_users

# Make user admin
python manage.py make_admin <username>

# Check user status
python manage.py check_user <username>

# Create superuser
python manage.py createsuperuser
```

### Data Management
```bash
# Populate leave types
python manage.py populate_leave_types

# Create leave balances
python manage.py create_leave_balances

# Check system
python manage.py check

# Show migrations
python manage.py showmigrations
```

### Server Management
```bash
# Start server
python manage.py runserver

# Start on specific port
python manage.py runserver 8080

# Start on all interfaces
python manage.py runserver 0.0.0.0:8000
```

---

## 📊 Sample Data

### Default Leave Types
1. **Annual Leave** - 20 days
2. **Sick Leave** - 15 days
3. **Casual Leave** - 12 days
4. **Maternity Leave** - 90 days
5. **Paternity Leave** - 7 days
6. **Bereavement Leave** - 5 days
7. **Study Leave** - 10 days
8. **Unpaid Leave** - 30 days

### Test Users
| Username | Role | Status |
|----------|------|--------|
| ranit | Admin | Active |
| renranit | Admin | Active |

---

## 🎨 UI Features

### Visual Elements
- **Color Codes:**
  - 🟢 Green = Approved
  - 🟡 Yellow = Pending
  - 🔴 Red = Rejected
  - ⚫ Gray = Cancelled

- **Icons:**
  - 📅 Calendar = Dates
  - 💼 Briefcase = Work-related
  - 📊 Charts = Reports
  - ⚙️ Gear = Settings
  - 👤 User = Profile
  - ✓ Check = Approved
  - ✗ Cross = Rejected
  - ⏰ Clock = Pending

### Responsive Design
- Desktop: Full layout
- Tablet: Adjusted layout
- Mobile: Stacked layout

---

## ⚡ Quick Troubleshooting

### Server won't start
```bash
# Check if port is in use
netstat -ano | findstr :8000

# Kill process if needed
taskkill /PID <process_id> /F

# Restart server
python manage.py runserver
```

### Cannot login
```bash
# Check if user exists
python manage.py list_users

# Reset password via shell
python manage.py shell
>>> from leaves.models import CustomUser
>>> user = CustomUser.objects.get(username='ranit')
>>> user.set_password('newpassword')
>>> user.save()
>>> exit()
```

### No leave balances
```bash
# Create balances for all users
python manage.py create_leave_balances
```

### No leave categories
```bash
# Populate default categories
python manage.py populate_leave_types
```

---

## 📱 Mobile Access

### From Same Network
1. Find your IP address:
   ```bash
   ipconfig
   # Look for IPv4 Address
   ```

2. Start server on all interfaces:
   ```bash
   python manage.py runserver 0.0.0.0:8000
   ```

3. Access from mobile:
   ```
   http://[YOUR_IP]:8000
   ```

### Example
```
http://192.168.1.100:8000
```

---

## 🎓 Learning Path

### For New Users
1. ✅ Login and explore dashboard
2. ✅ Apply for leave
3. ✅ Check leave balance
4. ✅ View leave history
5. ✅ Cancel a request

### For New Admins
1. ✅ Access admin panel
2. ✅ Add new employee
3. ✅ Approve a leave request
4. ✅ Create leave category
5. ✅ View reports
6. ✅ Manage employee accounts

---

## 📚 Additional Resources

- **Full Documentation:** PROJECT_DOCUMENTATION.md
- **Testing Guide:** TESTING_CHECKLIST.md
- **Setup Guide:** SETUP_GUIDE.md
- **README:** README.md

---

## 🆘 Getting Help

### Self-Help
1. Check error messages carefully
2. Review documentation files
3. Check server logs
4. Verify database status

### Command-Line Help
```bash
# Get help for any command
python manage.py help

# Help for specific command
python manage.py help make_admin
```

---

## ✅ Quick Verification

Run these commands to verify everything is working:

```bash
# 1. System check
python manage.py check

# 2. List users
python manage.py list_users

# 3. Check migrations
python manage.py showmigrations leaves

# 4. Access main page
# Open browser: http://127.0.0.1:8000
```

**If all pass:** ✅ System is ready!

---

**Last Updated:** October 30, 2025
**Version:** 1.0
**Support:** Check documentation files for detailed information
