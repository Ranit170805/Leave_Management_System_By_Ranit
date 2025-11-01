from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, LeaveCategory, LeaveBalance, LeaveRequest, Notification


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    """Custom employee admin"""
    list_display = ['username', 'email', 'first_name', 'last_name', 'position', 'department', 'is_admin', 'is_staff']
    list_filter = ['is_admin', 'is_staff', 'is_active', 'department']
    search_fields = ['username', 'email', 'first_name', 'last_name', 'employee_id', 'position']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Employee Info', {'fields': ('phone_number', 'department', 'employee_id', 'position', 'is_admin')}),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Employee Info', {'fields': ('phone_number', 'department', 'employee_id', 'position', 'is_admin')}),
    )


@admin.register(LeaveCategory)
class LeaveCategoryAdmin(admin.ModelAdmin):
    """Leave category admin"""
    list_display = ['name', 'default_days', 'is_active', 'created_at']
    list_filter = ['is_active']
    search_fields = ['name']
    ordering = ['name']


@admin.register(LeaveBalance)
class LeaveBalanceAdmin(admin.ModelAdmin):
    """Leave balance admin"""
    list_display = ['user', 'leave_category', 'total_days', 'used_days', 'remaining_days', 'year']
    list_filter = ['year', 'leave_category']
    search_fields = ['user__username', 'user__email']
    ordering = ['-year', 'user']


@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    """Leave request admin"""
    list_display = ['user', 'leave_category', 'start_date', 'end_date', 'days_requested', 'status', 'created_at']
    list_filter = ['status', 'leave_category', 'created_at']
    search_fields = ['user__username', 'user__email', 'reason']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    """Notification admin"""
    list_display = ['user', 'message', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['user__username', 'message']
    ordering = ['-created_at']
