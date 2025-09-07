from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .forms import BusinessRegistrationForm, LoginForm
from .models import Business, Branch, User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def register_business(request):
    if request.method == "POST":
        form = BusinessRegistrationForm(request.POST)
        if form.is_valid():
            business = form.save()
            branches_raw = form.cleaned_data.get("branches","")
            if branches_raw:
                for name in [b.strip() for b in branches_raw.split(",") if b.strip()]:
                    Branch.objects.create(business=business, name=name)
            if form.cleaned_data.get("create_admin"):
                username = form.cleaned_data.get("admin_username")
                pwd = form.cleaned_data.get("admin_password")
                email = form.cleaned_data.get("admin_email")
                if username and pwd:
                    u = User.objects.create_user(username=username, password=pwd, email=email, business=business, role="boss")
            messages.success(request, "Business registered successfully.")
            return redirect("accounts:login")
    else:
        form = BusinessRegistrationForm()
    return render(request, "accounts/register_business.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            u = authenticate(username=form.cleaned_data["username"], password=form.cleaned_data["password"])
            if u:
                login(request, u)
                return redirect("home")
            messages.error(request, "Invalid credentials")
    else:
        form = LoginForm()
    return render(request, "accounts/login.html", {"form": form})

@login_required
def logout_view(request):
    logout(request)
    return redirect("home")
