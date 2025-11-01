# Leave Management System - Complete Documentation

## 📋 Project Overview

A comprehensive web-based Leave Management System built with Django for managing employee leave requests, approvals, and tracking.

### ✨ Key Features

#### For Employees:
- Apply for leave with date selection
- View leave balance and usage
- Track leave request status
- View leave history with filters
- Receive notifications
- Cancel pending requests
- Live days calculator

#### For Administrators:
- Employee management (Add, Edit, Delete, Activate/Deactivate)
- Approve/Reject leave requests with comments
- Manage leave categories
- View comprehensive reports and analytics
- Department-based filtering
- User activity tracking

## 🏗️ Project Structure

```
leave_management/
├── leaves/                          # Main application
│   ├── management/commands/         # Custom management commands
│   │   ├── create_leave_balances.py
│   │   ├── populate_leave_types.py
│   │   ├── make_admin.py
│   │   ├── list_users.py
│   │   └── check_user.py
│   ├── migrations/                  # Database migrations
│   ├── models.py                    # Database models
│   ├── views.py                     # View logic
│   ├── forms.py                     # Form definitions
│   ├── urls.py                      # URL routing
│   ├── admin.py                     # Admin configuration
│   └── context_processors.py       # Context processors
├── templates/                       # HTML templates
│   └── leaves/
│       ├── base.html                # Base template
│       ├── login.html               # Login page
│       ├── register.html            # Registration page
│       ├── user_dashboard.html      # Employee dashboard
│       ├── admin_dashboard.html     # Admin dashboard
│       ├── admin_panel.html         # Admin control panel
│       ├── apply_leave.html         # Leave application form
│       ├── my_leaves.html           # Leave history
│       ├── leave_balance.html       # Balance tracking
│       ├── admin_manage_users.html  # Employee management
│       ├── admin_add_user.html      # Add employee
│       ├── admin_edit_user.html     # Edit employee
│       ├── admin_user_detail.html   # Employee details
│       └── ...                      # Other templates
├── static/                          # Static files (CSS, JS, images)
├── leave_management/                # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── db.sqlite3                       # Database
├── manage.py                        # Django management script
├── requirements.txt                 # Python dependencies
└── README.md                        # Project readme

```

## 🗄️ Database Models

### CustomUser (Employee)
- Username, Email, Password
- First Name, Last Name
- Phone Number
- Department
- Employee ID
- Position (Job Title)
- Admin Status (is_admin, is_staff, is_superuser)
- Active Status

### LeaveCategory
- Name (e.g., Annual Leave, Sick Leave)
- Description
- Default Days
- Active Status
- Created/Updated timestamps

### LeaveBalance
- User (Foreign Key)
- Leave Category (Foreign Key)
- Total Days
- Used Days
- Remaining Days (calculated)
- Year

### LeaveRequest
- User (Foreign Key)
- Leave Category (Foreign Key)
- Start Date
- End Date
- Days Requested
- Reason
- Status (Pending, Approved, Rejected, Cancelled)
- Admin Comment
- Created/Updated timestamps

### Notification
- User (Foreign Key)
- Message
- Read Status
- Created timestamp

## 🔐 User Roles & Permissions

### Regular Employee
**Access:**
- Dashboard with leave statistics
- Apply for leave
- View own leave history
- Check leave balance
- View notifications
- Cancel pending requests

**Restrictions:**
- Cannot approve/reject leaves
- Cannot manage other employees
- Cannot access admin panel

### Administrator
**Access:**
- All employee features
- Admin Dashboard with system statistics
- Employee Management:
  - Add new employees
  - Edit employee details
  - Deactivate/Activate accounts
  - View employee profiles
- Leave Request Management:
  - View all requests
  - Approve/Reject requests
  - Add admin comments
- Leave Category Management:
  - Create/Edit/Delete categories
  - Set default days
- Reports & Analytics:
  - System-wide statistics
  - Department insights
  - Usage reports

## 🌐 URL Structure

### Authentication
- `/` - Login page
- `/register/` - Registration
- `/logout/` - Logout
- `/password-reset/` - Password reset

### Employee URLs
- `/dashboard/` - Dashboard (role-based)
- `/apply-leave/` - Apply for leave
- `/my-leaves/` - Leave history
- `/leave-balance/` - Balance tracking
- `/cancel-leave/<id>/` - Cancel request
- `/notifications/` - Notifications

### Admin URLs
- `/admin/panel/` - Admin control panel
- `/admin/users/` - Employee management
- `/admin/users/add/` - Add employee
- `/admin/users/edit/<id>/` - Edit employee
- `/admin/users/delete/<id>/` - Deactivate employee
- `/admin/users/activate/<id>/` - Activate employee
- `/admin/users/detail/<id>/` - Employee details
- `/admin/leave-requests/` - Manage requests
- `/admin/approve-leave/<id>/` - Approve/Reject
- `/admin/categories/` - Manage categories
- `/admin/reports/` - View reports

## 🎨 UI/UX Features

### Design Elements
- **Framework:** Tailwind CSS
- **Icons:** Font Awesome 6.4.0
- **Color Scheme:** 
  - Primary: Indigo/Purple gradients
  - Success: Green
  - Warning: Yellow
  - Danger: Red
- **Responsive:** Mobile-friendly design
- **Animations:** Smooth transitions and hover effects

### User Experience
- Live days calculator on leave application
- Color-coded status badges
- Progress bars for leave balance
- Quick action buttons
- Filter and search functionality
- Empty state messages
- Confirmation dialogs
- Success/Error notifications

## 📊 Statistics & Reporting

### Dashboard Statistics
**Employee Dashboard:**
- Total leave requests
- Pending requests
- Approved requests
- Leave balance by category

**Admin Dashboard:**
- Total system requests
- Pending requests count
- Approved/Rejected counts
- Total active employees
- Recent requests table

### Reports Page
- Leave usage by category
- Employee leave statistics
- Department-wise analysis
- Monthly/Yearly trends

## 🔧 Management Commands

### Setup Commands
```bash
# Populate default leave types
python manage.py populate_leave_types

# Create leave balances for existing users
python manage.py create_leave_balances

# Make a user an administrator
python manage.py make_admin <username>

# List all users in the system
python manage.py list_users

# Check user admin status
python manage.py check_user <username>
```

## 🚀 Deployment Checklist

### Development Environment
- [x] Django installed
- [x] Database migrations applied
- [x] Static files configured
- [x] Templates created
- [x] Admin users created
- [x] Leave categories populated

### Pre-Production
- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Set strong SECRET_KEY
- [ ] Configure email settings
- [ ] Set up proper database (PostgreSQL/MySQL)
- [ ] Configure static file serving
- [ ] Set up media file storage

### Production
- [ ] Use production server (Gunicorn/uWSGI)
- [ ] Configure reverse proxy (Nginx/Apache)
- [ ] Enable HTTPS
- [ ] Set up backup strategy
- [ ] Configure logging
- [ ] Set up monitoring
- [ ] Performance optimization

## 🔒 Security Features

- CSRF protection enabled
- Password hashing (Django default)
- Login required for all features
- Permission-based access control
- SQL injection prevention (ORM)
- XSS protection (template escaping)
- Session management

## 📱 Browser Compatibility

- Chrome (Latest)
- Firefox (Latest)
- Safari (Latest)
- Edge (Latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## 🐛 Known Issues & Solutions

### Issue: Django Admin Panel (Python 3.14 Compatibility)
**Status:** Resolved
**Solution:** Custom admin panel created, Django admin link removed

### Issue: CSS Lint Warnings in Templates
**Status:** False positive
**Solution:** Ignore - Django template syntax inside inline styles

## 📈 Future Enhancements

### Planned Features
- [ ] Email notifications
- [ ] Calendar view for leaves
- [ ] Export reports to PDF/Excel
- [ ] Leave carry-forward functionality
- [ ] Multi-year leave tracking
- [ ] Leave policies configuration
- [ ] Mobile app
- [ ] REST API
- [ ] Bulk leave operations
- [ ] Advanced analytics dashboard

## 🤝 Support & Maintenance

### Common Tasks

**Add New Employee:**
1. Login as admin
2. Go to Users → Add New Employee
3. Fill in required details
4. Submit form
5. Leave balances auto-created

**Approve Leave Request:**
1. Login as admin
2. Go to All Requests
3. Click on request
4. Approve/Reject with optional comment

**Create New Leave Category:**
1. Login as admin
2. Go to Categories
3. Click Add Category
4. Set name, description, default days
5. Save

**Reset User Password:**
1. Use Django admin command
2. Or implement password reset feature
3. User can use "Forgot Password" link

## 📞 Technical Support

For technical issues or questions:
- Check this documentation
- Review code comments
- Run `python manage.py check`
- Check server logs
- Verify database migrations

---

**Version:** 1.0
**Last Updated:** October 30, 2025
**Framework:** Django 4.2.25
**Python Version:** 3.14
