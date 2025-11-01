# Quick Setup Guide - Leave Management System

## Step-by-Step Instructions

### 1. Open Command Prompt/Terminal
Navigate to the project directory:
```bash
cd C:\Users\serey.phem\Desktop\django\leave_management
```

### 2. Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Required Packages
```bash
pip install -r requirements.txt
```

### 5. Create Database Tables
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Admin Account
```bash
python manage.py createsuperuser
```
- Enter username (e.g., admin)
- Enter email address
- Enter password (twice)

### 7. Run the Development Server
```bash
python manage.py runserver
```

### 8. Access the Application
Open your browser and go to:
- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

### 9. Initial Setup in Application

#### A. Login as Admin
1. Go to http://127.0.0.1:8000/admin/
2. Login with your superuser credentials
3. Make your account an admin:
   - Click on "Users"
   - Click on your username
   - Check the "Is admin" checkbox
   - Save

#### B. Create Leave Categories
1. Go to http://127.0.0.1:8000/
2. Login with your admin account
3. Click on "Categories" in the navigation
4. Add leave categories like:
   - **Annual Leave**: 20 days
   - **Sick Leave**: 10 days
   - **Emergency Leave**: 5 days
   - **Casual Leave**: 12 days

#### C. Register Regular Users
1. Logout from admin
2. Click "Register" 
3. Create a regular user account
4. Login with the new account to test user features

### 10. Test the System

**As Regular User:**
- ✓ Apply for leave
- ✓ View leave balance
- ✓ Check leave history
- ✓ View notifications

**As Admin:**
- ✓ Review leave requests
- ✓ Approve/reject requests
- ✓ Manage categories
- ✓ View reports

## Common Issues & Solutions

### Issue: "No module named django"
**Solution**: Install Django
```bash
pip install django
```

### Issue: Database errors
**Solution**: Delete db.sqlite3 and run migrations again
```bash
del db.sqlite3  # Windows
# or
rm db.sqlite3   # Mac/Linux

python manage.py makemigrations
python manage.py migrate
```

### Issue: Port already in use
**Solution**: Use a different port
```bash
python manage.py runserver 8001
```

### Issue: Static files not loading
**Solution**: 
```bash
python manage.py collectstatic
```

## Quick Reference

### Common Commands
```bash
# Start server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Access Django shell
python manage.py shell

# Collect static files
python manage.py collectstatic
```

### Default URLs
- Homepage/Login: http://127.0.0.1:8000/
- Register: http://127.0.0.1:8000/register/
- Dashboard: http://127.0.0.1:8000/dashboard/
- Admin Panel: http://127.0.0.1:8000/admin/

## Login Credentials

**Admin Account**: (Created during setup)
- Username: [Your chosen username]
- Password: [Your chosen password]

**Regular User**: (Register through the app)
- Create via registration page

## Need Help?

1. Check README.md for detailed documentation
2. Review error messages in terminal
3. Check Django documentation: https://docs.djangoproject.com/

---

**Happy Testing!** 🚀
