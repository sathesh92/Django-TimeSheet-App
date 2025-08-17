from django.shortcuts import render
from django.http import HttpResponse
from .models import Employee, Project, Timesheet
def index(request):
    return HttpResponse("Welcome to the Timesheet Tracker App!")
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'tracker/employee_list.html', {'employees': employees})
def project_list(request):
    projects = Project.objects.all()
    return render(request, 'tracker/project_list.html', {'projects': projects}) 
def timesheet_list(request):
    timesheets = Timesheet.objects.all()
    return render(request, 'tracker/timesheet_list.html', {'timesheets': timesheets})
def timesheet_detail(request, pk):
    timesheet = Timesheet.objects.get(pk=pk)
    return render(request, 'tracker/timesheet_detail.html', {'timesheet': timesheet})
def employee_detail(request, pk):
    employee = Employee.objects.get(pk=pk)
    return render(request, 'tracker/employee_detail.html', {'employee': employee})  
def project_detail(request, pk):
    project = Project.objects.get(pk=pk)
    return render(request, 'tracker/project_detail.html', {'project': project})
from django.shortcuts import render,redirect
from .forms import EmployeeForm, ProjectForm, TimesheetForm 
def create_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'tracker/employee_form.html', {'form': form})
def create_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = ProjectForm()
    return render(request, 'tracker/project_form.html', {'form': form})
def create_timesheet(request):
    if request.method == 'POST':
        form = TimesheetForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('timesheet_list')
    else:
        form = TimesheetForm()
    return render(request, 'tracker/timesheet_form.html', {'form': form})
def update_employee(request, pk):
    employee = Employee.objects.get(pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_detail', pk=pk)
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'tracker/employee_form.html', {'form': form})
def update_project(request, pk):
    project = Project.objects.get(pk=pk)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('project_detail', pk=pk)
    else:
        form = ProjectForm(instance=project)
    return render(request, 'tracker/project_form.html', {'form': form})
def update_timesheet(request, pk):
    timesheet = Timesheet.objects.get(pk=pk)
    if request.method == 'POST':
        form = TimesheetForm(request.POST, instance=timesheet)
        if form.is_valid():
            form.save()
            return redirect('timesheet_detail', pk=pk)
    else:
        form = TimesheetForm(instance=timesheet)
    return render(request, 'tracker/timesheet_form.html', {'form': form})
def delete_employee(request, pk):
    employee = Employee.objects.get(pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')
    return render(request, 'tracker/employee_confirm_delete.html', {'employee': employee})  
def delete_project(request, pk):
    project = Project.objects.get(pk=pk)
    if request.method == 'POST':
        project.delete()
        return redirect('project_list')
    return render(request, 'tracker/project_confirm_delete.html', {'project': project})
def delete_timesheet(request, pk):
    timesheet = Timesheet.objects.get(pk=pk)
    if request.method == 'POST':
        timesheet.delete()
        return redirect('timesheet_list')
    return render(request, 'tracker/timesheet_confirm_delete.html', {'timesheet': timesheet})
def home(request):
    context = {
        'total_employees': Employee.objects.count(),
        'total_projects': Project.objects.count(),
        'total_timesheets': Timesheet.objects.count(),
    }
    return render(request, 'home.html',context)