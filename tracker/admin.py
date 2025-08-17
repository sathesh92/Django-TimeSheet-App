from django.contrib import admin
from .models import Employee, Project, Timesheet
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('user','name', 'employee_id', 'department', 'role')
    search_fields = ('user__username', 'employee_id', 'department')
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_date', 'end_date')
    search_fields = ('name',)
@admin.register(Timesheet)
class TimesheetAdmin(admin.ModelAdmin): 
    list_display = ('employee', 'project', 'date', 'hours_worked', 'status')
    list_filter = ('status', 'date')
    search_fields = ('employee__user__username', 'project__name', 'date')
    ordering = ('-date',)
