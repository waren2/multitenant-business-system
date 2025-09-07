from django.db import models

# Create your models here.


from django.db import models
from accounts.models import Business, Branch

class Employee(models.Model):
    business = models.ForeignKey(Business, on_delete=models.CASCADE)
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=255)
    salary = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    loans = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    kpi = models.DecimalField(max_digits=6, decimal_places=2, default=0)

    def net_month_salary(self):
        return self.salary - self.deductions - self.loans

    def __str__(self):
        return self.name
