from django.urls import path
from employees.views import EmployeeAPI

urlpatterns = [
    path("employees", EmployeeAPI.as_view()),
    path("employees/<str:employee_id>", EmployeeAPI.as_view()),
]
