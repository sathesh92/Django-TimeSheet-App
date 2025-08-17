from django.urls import path,include
from django.contrib import auth
from django.contrib.auth import views as auth_views
from . import views
urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='tracker/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('dashboard/', views.home, name='dashboard'),
    path('',views.home, name='home'),
    path('employees/', views.employee_list, name='employee_list'),
    path('employees/<int:pk>/', views.employee_detail, name='employee_detail'),
    path('projects/<int:pk>/', views.project_detail, name='project_detail'),
    path('timesheets/<int:pk>/', views.timesheet_detail, name='timesheet_detail'),
    path('projects/', views.project_list, name='project_list'),
    path('timesheets/', views.timesheet_list, name='timesheet_list'),
    path('employees/add/', views.create_employee, name='add_employee'),
    path('projects/add/', views.create_project, name='add_project'),
    path('timesheets/add/', views.create_timesheet, name='add_timesheet'),
    path('employees/<int:pk>/edit/', views.update_employee, name='edit_employee'),
    path('projects/<int:pk>/edit/', views.update_project, name='edit_project'),
    path('timesheets/<int:pk>/edit/', views.update_timesheet, name='edit_timesheet'),
    path('employees/<int:pk>/delete/', views.delete_employee, name='delete_employee'),
    path('projects/<int:pk>/delete/', views.delete_project, name='delete_project'),
    path('timesheets/<int:pk>/delete/', views.delete_timesheet, name='delete_timesheet'),
]