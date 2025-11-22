from django.shortcuts import render
from django.http import JsonResponse
from students.models import Students
from .serializers import StudentSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view

#function based view 
@api_view(['GET','POST'])
def studentview(request):
    if request.method=='GET':
    
       student = Students.objects.all()
       serializer = StudentSerializer(student, many=True)
   
       return Response(serializer.data)
    
    elif request.method =='POST':
        
        serializer= StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.data)
@api_view(['GET', 'PUT','DELETE'])
def studentviewdetails(request,pk):
    try:
        student=Students.objects.get(pk=pk)
    except Students.DoesNotExist:
         return Response({'error': 'Student not found'}, status=404)
    
    if request.method=='GET':
        serializer=StudentSerializer(student)
        return Response(serializer.data)
    
    elif request.method=='PUT':
        serializer=StudentSerializer(student, data=request.data)
        if serializer.is_valid():
            serializer.save()

        return Response(serializer.data)
    
    elif request.method == 'DELETE':
        student.delete()
        return Response({'student':'deleted'}, status=404)
# Create your views here.