from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from employees.serializers import EmployeeSerializer
from employees.services.employee_service import EmployeeService

class EmployeeAPI(APIView):
    def post(self, request):
        try:
            employee = EmployeeService.create_employee(request.data)
            return Response(EmployeeSerializer(employee).data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, employee_id=None):
        if employee_id:
            employee = EmployeeService.get_employee(employee_id)
            if not employee:
                return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
            return Response(EmployeeSerializer(employee).data)
        elif "department" in request.query_params:
            employees = EmployeeService.list_employees_by_department(request.query_params["department"])
            return Response(EmployeeSerializer(employees, many=True).data)
        elif "skill" in request.query_params:
            employees = EmployeeService.search_employees_by_skill(request.query_params["skill"])
            return Response(EmployeeSerializer(employees, many=True).data)
        return Response({"error": "Invalid query"}, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, employee_id):
        employee = EmployeeService.update_employee(employee_id, request.data)
        if not employee:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(EmployeeSerializer(employee).data)

    def delete(self, request, employee_id):
        success = EmployeeService.delete_employee(employee_id)
        if not success:
            return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response({"message": "Employee deleted"}, status=status.HTTP_200_OK)
