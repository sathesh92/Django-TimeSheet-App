from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
class Employee(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name= models.CharField(max_length=100,null=True, blank=True)
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=100)
    role = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.name} ({self.employee_id})"
class Project(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.name
class Timesheet(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    date = models.DateField(default=timezone.now)
    hours_worked = models.DecimalField(max_digits=4, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=20,
        choices=[('sumbitted', 'Submitted'), ('approved', 'Approved'), ('rejected', 'Rejected')],
        default='Sumbitted'
    )

    class Meta:
        unique_together = ('employee', 'project', 'date')

    def __str__(self):
        return f"{self.employee} - {self.project} - {self.date}"
