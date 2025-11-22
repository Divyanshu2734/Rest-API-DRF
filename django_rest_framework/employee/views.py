from django.shortcuts import render
from rest_framework.views import APIView
from.models import Employee
from . serializer import EmployeeSerializer
from rest_framework import status
from rest_framework.response import Response
# Create your views here.

class Employees(APIView):
    def get(self,request):
        employee=Employee.objects.all()
        serializer= EmployeeSerializer(employee, many=True)
        return Response(serializer.data)
    
    def post(self,request):
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

class Empdetails(APIView):
    def get_object(self,pk):
        try:
            return Employee.objects.get(pk=pk)
        except Employee.DoesNotExist :
            return Response({'error': 'Student not found'}, status=404)
        
    def get(self,request, pk):
        employee=self.get_object(pk)
        serializer=EmployeeSerializer(employee)
        return Response(serializer.data)
    
    def put(self,request, pk):
        employee=self.get_object(pk)
        serializer=EmployeeSerializer(employee, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
    def delete(self,request,pk):
        employee=self.get_object(pk)
        employee.delete()
        return Response({'student':'deleted'}, status=404)
