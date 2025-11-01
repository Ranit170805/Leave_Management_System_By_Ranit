from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordResetForm
from .models import CustomUser, LeaveRequest, LeaveCategory, LeaveBalance
from django.core.exceptions import ValidationError
from datetime import date


class UserRegistrationForm(UserCreationForm):
    """Employee registration form"""
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email Address'
    }))
    first_name = forms.CharField(required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'First Name'
    }))
    last_name = forms.CharField(required=True, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Last Name'
    }))
    
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'first_name', 'last_name', 
                  'phone_number', 'department', 'employee_id', 'position', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Department'}),
            'employee_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Employee ID'}),
            'position': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Job Position/Title'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Password'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control', 'placeholder': 'Confirm Password'})


class UserLoginForm(AuthenticationForm):
    """User login form"""
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Username'
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password'
    }))


class LeaveRequestForm(forms.ModelForm):
    """Leave request form"""
    class Meta:
        model = LeaveRequest
        fields = ['leave_category', 'start_date', 'end_date', 'reason']
        widgets = {
            'leave_category': forms.Select(attrs={
                'class': 'form-control',
                'required': True
            }),
            'start_date': forms.DateInput(attrs={
                'class': 'form-control', 
                'type': 'date',
                'required': True
            }),
            'end_date': forms.DateInput(attrs={
                'class': 'form-control', 
                'type': 'date',
                'required': True
            }),
            'reason': forms.Textarea(attrs={
                'class': 'form-control', 
                'rows': 4, 
                'placeholder': 'Please provide a reason for your leave request',
                'required': True
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Only show active leave categories
        self.fields['leave_category'].queryset = LeaveCategory.objects.filter(is_active=True)
        self.fields['leave_category'].empty_label = "Select Leave Type"
    
    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')
        
        if start_date and end_date:
            if start_date > end_date:
                raise ValidationError("End date must be after start date.")
            
            if start_date < date.today():
                raise ValidationError("Start date cannot be in the past.")
        
        return cleaned_data


class LeaveApprovalForm(forms.ModelForm):
    """Form for admin to approve/reject leave"""
    class Meta:
        model = LeaveRequest
        fields = ['status', 'admin_comment']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-control'}),
            'admin_comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Add comments (optional)'}),
        }


class LeaveCategoryForm(forms.ModelForm):
    """Leave category form"""
    class Meta:
        model = LeaveCategory
        fields = ['name', 'description', 'default_days', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Category Name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Description'}),
            'default_days': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Default Days'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class LeaveBalanceForm(forms.ModelForm):
    """Leave balance form"""
    class Meta:
        model = LeaveBalance
        fields = ['user', 'leave_category', 'total_days', 'year']
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
            'leave_category': forms.Select(attrs={'class': 'form-control'}),
            'total_days': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Total Days'}),
            'year': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Year'}),
        }


class CustomPasswordResetForm(PasswordResetForm):
    """Custom password reset form"""
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email Address'
    }))
