from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Authentication URLs
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # Password Reset URLs
    path('password-reset/', 
         auth_views.PasswordResetView.as_view(
             template_name='leaves/password_reset.html',
             email_template_name='leaves/password_reset_email.html',
             subject_template_name='leaves/password_reset_subject.txt'
         ), 
         name='password_reset'),
    path('password-reset/done/', 
         auth_views.PasswordResetDoneView.as_view(
             template_name='leaves/password_reset_done.html'
         ), 
         name='password_reset_done'),
    path('password-reset-confirm/<uidb64>/<token>/', 
         auth_views.PasswordResetConfirmView.as_view(
             template_name='leaves/password_reset_confirm.html'
         ), 
         name='password_reset_confirm'),
    path('password-reset-complete/', 
         auth_views.PasswordResetCompleteView.as_view(
             template_name='leaves/password_reset_complete.html'
         ), 
         name='password_reset_complete'),
    
    # Dashboard
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # User Leave URLs
    path('apply-leave/', views.apply_leave_view, name='apply_leave'),
    path('my-leaves/', views.my_leaves_view, name='my_leaves'),
    path('leave-balance/', views.leave_balance_view, name='leave_balance'),
    path('cancel-leave/<int:pk>/', views.cancel_leave_view, name='cancel_leave'),
    path('notifications/', views.notifications_view, name='notifications'),
    
    # Admin URLs
    path('admin/panel/', views.admin_panel_view, name='admin_panel'),
    path('admin/leave-requests/', views.admin_leave_requests_view, name='admin_leave_requests'),
    path('admin/approve-leave/<int:pk>/', views.approve_reject_leave_view, name='approve_reject_leave'),
    path('admin/categories/', views.manage_categories_view, name='manage_categories'),
    path('admin/categories/edit/<int:pk>/', views.edit_category_view, name='edit_category'),
    path('admin/categories/delete/<int:pk>/', views.delete_category_view, name='delete_category'),
    path('admin/reports/', views.reports_view, name='reports'),
    
    # Admin User Management URLs
    path('admin/users/', views.manage_users_view, name='manage_users'),
    path('admin/users/add/', views.add_user_view, name='add_user'),
    path('admin/users/edit/<int:pk>/', views.edit_user_view, name='edit_user'),
    path('admin/users/delete/<int:pk>/', views.delete_user_view, name='delete_user'),
    path('admin/users/activate/<int:pk>/', views.activate_user_view, name='activate_user'),
    path('admin/users/detail/<int:pk>/', views.user_detail_view, name='user_detail'),
]
