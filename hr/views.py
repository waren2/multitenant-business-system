from django.shortcuts import render

# Create your views here.


from django.shortcuts import render, redirect
from .models import Employee
from accounts.models import Branch
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def employee_list(request):
    queryset = Employee.objects.filter(business=request.user.business)
    if request.method == "POST":
        name = request.POST.get("name")
        role = request.POST.get("role")
        salary = request.POST.get("salary") or 0
        branch_id = request.POST.get("branch")
        branch = Branch.objects.filter(id=branch_id).first() if branch_id else None
        Employee.objects.create(business=request.user.business, branch=branch, name=name, role=role, salary=salary)
        messages.success(request, "Employee added")
        return redirect("hr:employees")
    branches = Branch.objects.filter(business=request.user.business)
    return render(request, "hr/employees.html", {"employees": queryset, "branches": branches})
