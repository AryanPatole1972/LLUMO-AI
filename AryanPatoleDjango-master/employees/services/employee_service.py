from employees.repositories.employee_repository import EmployeeRepository

class EmployeeService:
    @staticmethod
    def create_employee(data):
        if EmployeeRepository.get_employee_by_id(data["employee_id"]):
            raise ValueError("Employee ID already exists")
        return EmployeeRepository.create_employee(data)

    @staticmethod
    def get_employee(employee_id):
        return EmployeeRepository.get_employee_by_id(employee_id)

    @staticmethod
    def update_employee(employee_id, updates):
        return EmployeeRepository.update_employee(employee_id, updates)

    @staticmethod
    def delete_employee(employee_id):
        return EmployeeRepository.delete_employee(employee_id)

    @staticmethod
    def list_employees_by_department(department):
        return EmployeeRepository.list_by_department(department)

    @staticmethod
    def search_employees_by_skill(skill):
        return EmployeeRepository.search_by_skill(skill)
    
    @staticmethod
    def average_salary_by_department():
        return EmployeeRepository.average_salary_by_department()
