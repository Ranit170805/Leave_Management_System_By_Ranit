from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Sum, Count
from django.http import JsonResponse
from django.utils import timezone
from datetime import datetime, date
from .models import CustomUser, LeaveRequest, LeaveCategory, LeaveBalance, Notification
from .forms import (UserRegistrationForm, UserLoginForm, LeaveRequestForm, 
                   LeaveApprovalForm, LeaveCategoryForm, LeaveBalanceForm,
                   CustomPasswordResetForm)


# ============== Authentication Views ==============

def register_view(request):
    """User registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create default leave balances for new user
            categories = LeaveCategory.objects.filter(is_active=True)
            current_year = timezone.now().year
            for category in categories:
                LeaveBalance.objects.create(
                    user=user,
                    leave_category=category,
                    total_days=category.default_days,
                    year=current_year
                )
            messages.success(request, 'Registration successful! Please log in.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'leaves/register.html', {'form': form})


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                return redirect('dashboard')
    else:
        form = UserLoginForm()
    
    return render(request, 'leaves/login.html', {'form': form})


@login_required
def logout_view(request):
    """User logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


# ============== Dashboard Views ==============

@login_required
def dashboard_view(request):
    """Main dashboard view"""
    user = request.user
    
    if user.is_admin or user.is_staff:
        # Admin dashboard
        total_requests = LeaveRequest.objects.count()
        pending_requests = LeaveRequest.objects.filter(status='pending').count()
        approved_requests = LeaveRequest.objects.filter(status='approved').count()
        rejected_requests = LeaveRequest.objects.filter(status='rejected').count()
        total_users = CustomUser.objects.filter(is_active=True, is_staff=False).count()
        
        recent_requests = LeaveRequest.objects.select_related('user', 'leave_category').all()[:10]
        
        context = {
            'total_requests': total_requests,
            'pending_requests': pending_requests,
            'approved_requests': approved_requests,
            'rejected_requests': rejected_requests,
            'total_users': total_users,
            'recent_requests': recent_requests,
        }
        return render(request, 'leaves/admin_dashboard.html', context)
    else:
        # User dashboard
        all_leave_requests = LeaveRequest.objects.filter(user=user)
        leave_balances = LeaveBalance.objects.filter(user=user, year=timezone.now().year)
        notifications = Notification.objects.filter(user=user, is_read=False)[:5]
        
        # Statistics
        total_leaves = all_leave_requests.count()
        pending_leaves = all_leave_requests.filter(status='pending').count()
        approved_leaves = all_leave_requests.filter(status='approved').count()
        
        # Recent requests for display
        recent_leave_requests = all_leave_requests.order_by('-created_at')[:5]
        
        context = {
            'leave_requests': recent_leave_requests,
            'leave_balances': leave_balances,
            'notifications': notifications,
            'total_leaves': total_leaves,
            'pending_leaves': pending_leaves,
            'approved_leaves': approved_leaves,
        }
        return render(request, 'leaves/user_dashboard.html', context)


# ============== User Leave Request Views ==============

@login_required
def apply_leave_view(request):
    """Apply for leave"""
    if request.method == 'POST':
        form = LeaveRequestForm(request.POST)
        if form.is_valid():
            leave_request = form.save(commit=False)
            leave_request.user = request.user
            
            # Check if user has sufficient leave balance
            current_year = timezone.now().year
            balance = LeaveBalance.objects.filter(
                user=request.user,
                leave_category=leave_request.leave_category,
                year=current_year
            ).first()
            
            if balance and float(balance.remaining_days) >= float(leave_request.days_requested):
                leave_request.save()
                messages.success(request, 'Leave request submitted successfully!')
                return redirect('my_leaves')
            else:
                messages.error(request, 'Insufficient leave balance!')
    else:
        form = LeaveRequestForm()
    
    # Get active leave categories
    form.fields['leave_category'].queryset = LeaveCategory.objects.filter(is_active=True)
    
    # Get user's leave balances
    current_year = timezone.now().year
    leave_balances = LeaveBalance.objects.filter(user=request.user, year=current_year)
    
    # Get recent requests
    recent_requests = LeaveRequest.objects.filter(user=request.user).order_by('-created_at')[:5]
    
    context = {
        'form': form,
        'leave_balances': leave_balances,
        'recent_requests': recent_requests,
    }
    
    return render(request, 'leaves/apply_leave.html', context)


@login_required
def my_leaves_view(request):
    """View user's leave history"""
    leaves = LeaveRequest.objects.filter(user=request.user).order_by('-created_at')
    
    # Get statistics
    total_count = leaves.count()
    pending_count = leaves.filter(status='pending').count()
    approved_count = leaves.filter(status='approved').count()
    rejected_count = leaves.filter(status='rejected').count()
    
    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter:
        leaves = leaves.filter(status=status_filter)
    
    context = {
        'leaves': leaves,
        'status_filter': status_filter,
        'total_count': total_count,
        'pending_count': pending_count,
        'approved_count': approved_count,
        'rejected_count': rejected_count,
    }
    
    return render(request, 'leaves/my_leaves.html', context)


@login_required
def leave_balance_view(request):
    """View user's leave balance"""
    current_year = timezone.now().year
    balances = LeaveBalance.objects.filter(user=request.user, year=current_year)
    
    context = {
        'balances': balances,
        'current_year': current_year,
    }
    return render(request, 'leaves/leave_balance.html', context)


@login_required
def cancel_leave_view(request, pk):
    """Cancel a leave request"""
    leave_request = get_object_or_404(LeaveRequest, pk=pk, user=request.user)
    
    if leave_request.status == 'pending':
        leave_request.status = 'cancelled'
        leave_request.save()
        messages.success(request, 'Leave request cancelled successfully!')
    else:
        messages.error(request, 'Only pending requests can be cancelled.')
    
    return redirect('my_leaves')


# ============== Admin Views ==============

@login_required
def admin_leave_requests_view(request):
    """Admin view for all leave requests"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    leaves = LeaveRequest.objects.select_related('user', 'leave_category').all()
    
    # Filters
    status_filter = request.GET.get('status')
    user_filter = request.GET.get('user')
    category_filter = request.GET.get('category')
    
    if status_filter:
        leaves = leaves.filter(status=status_filter)
    if user_filter:
        leaves = leaves.filter(user__id=user_filter)
    if category_filter:
        leaves = leaves.filter(leave_category__id=category_filter)
    
    users = CustomUser.objects.filter(is_active=True, is_staff=False)
    categories = LeaveCategory.objects.filter(is_active=True)
    
    context = {
        'leaves': leaves,
        'users': users,
        'categories': categories,
        'status_filter': status_filter,
        'user_filter': user_filter,
        'category_filter': category_filter,
    }
    return render(request, 'leaves/admin_leave_requests.html', context)


@login_required
def approve_reject_leave_view(request, pk):
    """Approve or reject leave request"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    leave_request = get_object_or_404(LeaveRequest, pk=pk)
    
    if request.method == 'POST':
        form = LeaveApprovalForm(request.POST, instance=leave_request)
        if form.is_valid():
            leave = form.save(commit=False)
            leave.approved_by = request.user
            leave.save()
            
            # Update leave balance if approved
            if leave.status == 'approved':
                balance = LeaveBalance.objects.filter(
                    user=leave.user,
                    leave_category=leave.leave_category,
                    year=timezone.now().year
                ).first()
                
                if balance:
                    balance.used_days = float(balance.used_days) + float(leave.days_requested)
                    balance.save()
            
            # Create notification
            Notification.objects.create(
                user=leave.user,
                leave_request=leave,
                message=f'Your leave request from {leave.start_date} to {leave.end_date} has been {leave.status}.'
            )
            
            messages.success(request, f'Leave request {leave.status} successfully!')
            return redirect('admin_leave_requests')
    else:
        form = LeaveApprovalForm(instance=leave_request)
    
    context = {
        'form': form,
        'leave_request': leave_request,
    }
    return render(request, 'leaves/approve_leave.html', context)


@login_required
def manage_categories_view(request):
    """Manage leave categories"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    categories = LeaveCategory.objects.all()
    
    if request.method == 'POST':
        form = LeaveCategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Leave category created successfully!')
            return redirect('manage_categories')
    else:
        form = LeaveCategoryForm()
    
    context = {
        'categories': categories,
        'form': form,
    }
    return render(request, 'leaves/manage_categories.html', context)


@login_required
def edit_category_view(request, pk):
    """Edit leave category"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    category = get_object_or_404(LeaveCategory, pk=pk)
    
    if request.method == 'POST':
        form = LeaveCategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Leave category updated successfully!')
            return redirect('manage_categories')
    else:
        form = LeaveCategoryForm(instance=category)
    
    context = {
        'form': form,
        'category': category,
    }
    return render(request, 'leaves/edit_category.html', context)


@login_required
def delete_category_view(request, pk):
    """Delete leave category"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    category = get_object_or_404(LeaveCategory, pk=pk)
    category.delete()
    messages.success(request, 'Leave category deleted successfully!')
    return redirect('manage_categories')


@login_required
def reports_view(request):
    """Generate leave reports"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    # Get filter parameters
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    user_id = request.GET.get('user')
    category_id = request.GET.get('category')
    
    leaves = LeaveRequest.objects.select_related('user', 'leave_category').all()
    
    if start_date:
        leaves = leaves.filter(start_date__gte=start_date)
    if end_date:
        leaves = leaves.filter(end_date__lte=end_date)
    if user_id:
        leaves = leaves.filter(user__id=user_id)
    if category_id:
        leaves = leaves.filter(leave_category__id=category_id)
    
    # Statistics
    total_leaves = leaves.count()
    approved_leaves = leaves.filter(status='approved').count()
    rejected_leaves = leaves.filter(status='rejected').count()
    pending_leaves = leaves.filter(status='pending').count()
    
    users = CustomUser.objects.filter(is_active=True, is_staff=False)
    categories = LeaveCategory.objects.filter(is_active=True)
    
    context = {
        'leaves': leaves,
        'total_leaves': total_leaves,
        'approved_leaves': approved_leaves,
        'rejected_leaves': rejected_leaves,
        'pending_leaves': pending_leaves,
        'users': users,
        'categories': categories,
        'start_date': start_date,
        'end_date': end_date,
        'user_id': user_id,
        'category_id': category_id,
    }
    return render(request, 'leaves/reports.html', context)


@login_required
def notifications_view(request):
    """View all notifications"""
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    
    # Mark as read
    notifications.update(is_read=True)
    
    context = {
        'notifications': notifications,
    }
    return render(request, 'leaves/notifications.html', context)


# ============== Admin User Management Views ==============

@login_required
def admin_panel_view(request):
    """Admin control panel overview"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    return render(request, 'leaves/admin_panel.html')


@login_required
def manage_users_view(request):
    """Admin view to manage all users"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    # Get filter parameters
    search_query = request.GET.get('search', '')
    department_filter = request.GET.get('department', '')
    status_filter = request.GET.get('status', '')
    
    users = CustomUser.objects.all().order_by('-date_joined')
    
    # Apply filters
    if search_query:
        users = users.filter(
            Q(username__icontains=search_query) |
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(employee_id__icontains=search_query) |
            Q(department__icontains=search_query) |
            Q(position__icontains=search_query)
        )
    
    if department_filter:
        users = users.filter(department__icontains=department_filter)
    
    if status_filter == 'active':
        users = users.filter(is_active=True, is_staff=False, is_superuser=False)
    elif status_filter == 'inactive':
        users = users.filter(is_active=False)
    elif status_filter == 'admin':
        users = users.filter(Q(is_admin=True) | Q(is_staff=True) | Q(is_superuser=True))
    
    # Statistics
    total_employees = CustomUser.objects.filter(is_active=True, is_staff=False, is_superuser=False).count()
    inactive_users = CustomUser.objects.filter(is_active=False).count()
    admin_users = CustomUser.objects.filter(Q(is_admin=True) | Q(is_staff=True) | Q(is_superuser=True)).count()
    
    # Get distinct departments
    departments = CustomUser.objects.exclude(department='').values_list('department', flat=True).distinct()
    
    context = {
        'users': users,
        'total_employees': total_employees,
        'inactive_users': inactive_users,
        'admin_users': admin_users,
        'departments': departments,
        'search_query': search_query,
        'department_filter': department_filter,
        'status_filter': status_filter,
    }
    return render(request, 'leaves/admin_manage_users.html', context)


@login_required
def add_user_view(request):
    """Admin view to add a new user"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            # Create leave balances for new user
            categories = LeaveCategory.objects.filter(is_active=True)
            current_year = timezone.now().year
            for category in categories:
                LeaveBalance.objects.create(
                    user=user,
                    leave_category=category,
                    total_days=category.default_days,
                    year=current_year
                )
            
            messages.success(request, f'User {user.username} created successfully!')
            return redirect('manage_users')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'leaves/admin_add_user.html', {'form': form})


@login_required
def edit_user_view(request, pk):
    """Admin view to edit a user"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    user = get_object_or_404(CustomUser, pk=pk)
    
    if request.method == 'POST':
        # Update user fields
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.phone_number = request.POST.get('phone_number', '')
        user.department = request.POST.get('department', '')
        user.employee_id = request.POST.get('employee_id', '')
        user.position = request.POST.get('position', '')
        
        # Update admin status
        is_admin = request.POST.get('is_admin') == 'on'
        user.is_admin = is_admin
        user.is_staff = is_admin
        
        user.save()
        messages.success(request, f'Employee {user.username} updated successfully!')
        return redirect('manage_users')
    
    context = {
        'edit_user': user,
    }
    return render(request, 'leaves/admin_edit_user.html', context)


@login_required
def delete_user_view(request, pk):
    """Admin view to delete/deactivate a user"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    user = get_object_or_404(CustomUser, pk=pk)
    
    if request.method == 'POST':
        # Don't actually delete, just deactivate
        user.is_active = False
        user.save()
        messages.success(request, f'User {user.username} has been deactivated.')
        return redirect('manage_users')
    
    context = {
        'delete_user': user,
    }
    return render(request, 'leaves/admin_delete_user.html', context)


@login_required
def activate_user_view(request, pk):
    """Admin view to activate a deactivated user"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    user = get_object_or_404(CustomUser, pk=pk)
    user.is_active = True
    user.save()
    messages.success(request, f'User {user.username} has been activated.')
    return redirect('manage_users')


@login_required
def user_detail_view(request, pk):
    """Admin view to see detailed user information"""
    if not (request.user.is_admin or request.user.is_staff):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('dashboard')
    
    user = get_object_or_404(CustomUser, pk=pk)
    leave_requests = LeaveRequest.objects.filter(user=user).order_by('-created_at')[:10]
    leave_balances = LeaveBalance.objects.filter(user=user, year=timezone.now().year)
    
    # Statistics
    total_leaves = LeaveRequest.objects.filter(user=user).count()
    approved_leaves = LeaveRequest.objects.filter(user=user, status='approved').count()
    pending_leaves = LeaveRequest.objects.filter(user=user, status='pending').count()
    rejected_leaves = LeaveRequest.objects.filter(user=user, status='rejected').count()
    
    context = {
        'view_user': user,
        'leave_requests': leave_requests,
        'leave_balances': leave_balances,
        'total_leaves': total_leaves,
        'approved_leaves': approved_leaves,
        'pending_leaves': pending_leaves,
        'rejected_leaves': rejected_leaves,
    }
    return render(request, 'leaves/admin_user_detail.html', context)
