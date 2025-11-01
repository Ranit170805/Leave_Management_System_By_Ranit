from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import MinValueValidator
from django.utils import timezone


class CustomUser(AbstractUser):
    """Extended user model for employees"""
    phone_number = models.CharField(max_length=15, blank=True)
    department = models.CharField(max_length=100, blank=True)
    employee_id = models.CharField(max_length=50, unique=True, null=True, blank=True)
    position = models.CharField(max_length=100, blank=True, help_text="Job position/title")
    date_joined = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.username} - {self.get_full_name()}"
    
    class Meta:
        verbose_name = 'Employee'
        verbose_name_plural = 'Employees'


class LeaveCategory(models.Model):
    """Leave types/categories"""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    default_days = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = 'Leave Category'
        verbose_name_plural = 'Leave Categories'
        ordering = ['name']


class LeaveBalance(models.Model):
    """Track leave balance for each user per leave category"""
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='leave_balances')
    leave_category = models.ForeignKey(LeaveCategory, on_delete=models.CASCADE)
    total_days = models.IntegerField(default=0, validators=[MinValueValidator(0)])
    used_days = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    remaining_days = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    year = models.IntegerField(default=timezone.now().year)
    
    def __str__(self):
        return f"{self.user.username} - {self.leave_category.name} ({self.year})"
    
    def save(self, *args, **kwargs):
        """Calculate remaining days before saving"""
        self.remaining_days = float(self.total_days) - float(self.used_days)
        super().save(*args, **kwargs)
    
    class Meta:
        verbose_name = 'Leave Balance'
        verbose_name_plural = 'Leave Balances'
        unique_together = ['user', 'leave_category', 'year']
        ordering = ['-year', 'user']


class LeaveRequest(models.Model):
    """Leave request model"""
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    )
    
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='leave_requests')
    leave_category = models.ForeignKey(LeaveCategory, on_delete=models.PROTECT)
    start_date = models.DateField()
    end_date = models.DateField()
    days_requested = models.DecimalField(max_digits=5, decimal_places=1, default=0)
    reason = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    admin_comment = models.TextField(blank=True)
    approved_by = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, blank=True, 
                                    related_name='approved_requests')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.leave_category.name} ({self.start_date} to {self.end_date})"
    
    def calculate_days(self):
        """Calculate number of days between start and end date"""
        if self.start_date and self.end_date:
            delta = self.end_date - self.start_date
            return delta.days + 1  # Include both start and end date
        return 0
    
    def save(self, *args, **kwargs):
        """Calculate days before saving"""
        if not self.days_requested:
            self.days_requested = self.calculate_days()
        super().save(*args, **kwargs)
    
    class Meta:
        verbose_name = 'Leave Request'
        verbose_name_plural = 'Leave Requests'
        ordering = ['-created_at']


class Notification(models.Model):
    """Notification model for leave status updates"""
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='notifications')
    leave_request = models.ForeignKey(LeaveRequest, on_delete=models.CASCADE, null=True, blank=True)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Notification for {self.user.username} - {self.created_at}"
    
    class Meta:
        verbose_name = 'Notification'
        verbose_name_plural = 'Notifications'
        ordering = ['-created_at']
