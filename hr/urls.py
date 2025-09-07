from django.urls import path
from .views import employee_list
app_name = "hr"
urlpatterns = [ path("", employee_list, name="employees") ]
