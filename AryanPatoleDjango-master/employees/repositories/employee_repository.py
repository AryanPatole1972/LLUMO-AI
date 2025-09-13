from employees.models import Employee
from django.core.exceptions import ObjectDoesNotExist

class EmployeeRepository:
    @staticmethod
    def create_employee(data):
        return Employee.objects.create(**data)

    @staticmethod
    def get_employee_by_id(employee_id):
        try:
            return Employee.objects.get(employee_id=employee_id)
        except ObjectDoesNotExist:
            return None

    @staticmethod
    def update_employee(employee_id, updates):
        employee = EmployeeRepository.get_employee_by_id(employee_id)
        if employee:
            for key, value in updates.items():
                setattr(employee, key, value)
            employee.save()
            return employee
        return None

    @staticmethod
    def delete_employee(employee_id):
        employee = EmployeeRepository.get_employee_by_id(employee_id)
        if employee:
            employee.delete()
            return True
        return False

    @staticmethod
    def list_by_department(department):
        return Employee.objects.filter(department=department).order_by("-joining_date")

    @staticmethod
    def search_by_skill(skill):
        return Employee.objects.filter(skills__icontains=skill)
    
    @staticmethod
    def average_salary_by_department(self):
        pipeline = [
            {"$group": {"_id": "$department", "avg_salary": {"$avg": "$salary"}}},
            {"$project": {"_id": 0, "department": "$_id", "avg_salary": 1}},
        ]
        return list(self.collection.aggregate(pipeline))

    
    
