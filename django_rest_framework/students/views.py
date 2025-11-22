from django.shortcuts import render
from django.http import HttpResponse
def student(request):
    students_data=[
        {'id':1, 'name': 'Divyanshu'}
    ]
    return HttpResponse(students_data)
# Create your views here.
