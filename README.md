# Leave Management System

A comprehensive web-based Leave Management System built with Django, SQLite, HTML, CSS, JavaScript, and Tailwind CSS.

## Project Overview

The Leave Management System is designed to help organizations manage employee or student leave requests efficiently. It allows users to apply for leave online, view leave history, and track approval status. Administrators can approve or reject leave requests and monitor overall leave records through an easy-to-use dashboard.

## Technologies Used

- **Backend**: Python (Django 4.2)
- **Database**: SQLite
- **Frontend**: HTML5, CSS3, JavaScript
- **CSS Framework**: Tailwind CSS (CDN)
- **Icons**: Font Awesome

## 📚 Documentation

**NEW! Comprehensive documentation available:**
- 📖 **[PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md)** - Complete technical documentation
- 🚀 **[QUICK_START.md](QUICK_START.md)** - Get started in 5 minutes
- ✅ **[TESTING_CHECKLIST.md](TESTING_CHECKLIST.md)** - Comprehensive testing guide
- 📊 **[PROJECT_STATUS.md](PROJECT_STATUS.md)** - Current project status
- 🔧 **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed setup instructions

## 🚀 Features

### User Features (Employee/Student)
- ✅ User registration with detailed profile information
- ✅ Secure login and logout functionality
- ✅ Password reset via email
- ✅ Apply for leave (specify type, duration, reason)
- ✅ View personal leave history with filtering options
- ✅ Track leave balance by category
- ✅ Receive notifications for leave status updates
- ✅ Cancel pending leave requests
- ✅ Modern and responsive dashboard

### Admin Features
- ✅ View all leave requests from users
- ✅ Approve or reject leave requests with comments
- ✅ Manage leave categories (Create, Update, Delete)
- ✅ Set default leave days per category
- ✅ View comprehensive reports by date, user, or leave type
- ✅ Filter and search leave requests
- ✅ Monitor system statistics
- ✅ User management through Django admin panel

## Project Structure

```
leave_management/
│
├── leave_management/          # Project configuration
│   ├── __init__.py
│   ├── settings.py           # Django settings
│   ├── urls.py               # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── leaves/                    # Main application
│   ├── migrations/           # Database migrations
│   ├── __init__.py
│   ├── admin.py             # Admin panel configuration
│   ├── apps.py
│   ├── models.py            # Database models
│   ├── views.py             # View functions
│   ├── forms.py             # Form definitions
│   └── urls.py              # App URL patterns
│
├── templates/                # HTML templates
│   └── leaves/
│       ├── base.html        # Base template
│       ├── login.html
│       ├── register.html
│       ├── user_dashboard.html
│       ├── admin_dashboard.html
│       ├── apply_leave.html
│       ├── my_leaves.html
│       ├── leave_balance.html
│       ├── notifications.html
│       ├── admin_leave_requests.html
│       ├── approve_leave.html
│       ├── manage_categories.html
│       ├── edit_category.html
│       ├── reports.html
│       └── password_reset_*.html
│
├── static/                   # Static files (CSS, JS, images)
├── media/                    # User-uploaded files
├── manage.py                # Django management script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone or Download the Project
```bash
cd C:\Users\serey.phem\Desktop\django\leave_management
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
# source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Admin)
```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin account.

### Step 6: Create Initial Leave Categories
After creating a superuser, you can:
1. Run the development server (see below)
2. Login as admin
3. Go to the "Categories" page
4. Create leave categories like:
   - Annual Leave (Default: 20 days)
   - Sick Leave (Default: 10 days)
   - Emergency Leave (Default: 5 days)
   - Casual Leave (Default: 12 days)

### Step 7: Run Development Server
```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Usage

### For Regular Users (Employees/Students)

1. **Register an Account**
   - Navigate to the registration page
   - Fill in your details (username, email, name, department, etc.)
   - Submit the form to create your account

2. **Login**
   - Use your username and password to login
   - You'll be redirected to your dashboard

3. **Apply for Leave**
   - Click "Apply Leave" from the dashboard or navigation
   - Select leave type, dates, and provide a reason
   - Submit the request

4. **Track Leave Requests**
   - View all your leave requests in "My Leaves"
   - Check status (Pending, Approved, Rejected)
   - Cancel pending requests if needed

5. **Check Leave Balance**
   - View remaining leave days by category
   - See usage statistics

### For Administrators

1. **Login as Admin**
   - Use your superuser credentials
   - Access the admin dashboard

2. **Review Leave Requests**
   - View all pending requests
   - Filter by status, user, or leave type
   - Approve or reject with comments

3. **Manage Leave Categories**
   - Create new leave types
   - Set default days for each category
   - Activate/deactivate categories

4. **Generate Reports**
   - View leave statistics
   - Filter by date range, user, or category
   - Export data for analysis

5. **Access Django Admin Panel**
   - Navigate to `/admin/`
   - Manage users, permissions, and all data

## Database Models

### CustomUser
- Extended Django User model
- Fields: username, email, first_name, last_name, user_type, phone_number, department, employee_id, is_admin

### LeaveCategory
- Leave types configuration
- Fields: name, description, default_days, is_active

### LeaveBalance
- Tracks user leave balance per category
- Fields: user, leave_category, total_days, used_days, remaining_days, year

### LeaveRequest
- Individual leave requests
- Fields: user, leave_category, start_date, end_date, days_requested, reason, status, admin_comment, approved_by

### Notification
- User notifications for leave updates
- Fields: user, leave_request, message, is_read

## Configuration

### Email Settings (for Password Reset)
By default, emails are sent to the console. To use a real email service, update `settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

### Static Files (Production)
```bash
python manage.py collectstatic
```

## Security Notes

1. **Change the SECRET_KEY** in `settings.py` before deploying to production
2. **Set DEBUG = False** in production
3. **Configure ALLOWED_HOSTS** for your domain
4. **Use environment variables** for sensitive information
5. **Enable HTTPS** in production

## Troubleshooting

### Issue: Tables don't exist
**Solution**: Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: Static files not loading
**Solution**: Collect static files
```bash
python manage.py collectstatic
```

### Issue: Can't create superuser
**Solution**: Ensure migrations are complete, then:
```bash
python manage.py createsuperuser
```

## Future Enhancements

- Email notifications (real SMTP)
- Leave request attachments
- Leave calendar view
- Multi-level approval workflow
- Leave carryforward functionality
- Holiday calendar integration
- Mobile app
- Advanced reporting with charts
- Leave request templates

## Support

For issues or questions:
1. Check the documentation
2. Review error logs
3. Contact system administrator

## License

This project is created for educational purposes.

## Author

Developed as a Leave Management System project using Django MVC architecture.

---

**Last Updated**: October 2024
