from django.shortcuts import render
from .serializer import Booklib

from rest_framework import viewsets
from .models import Books_lib
# Create your views here.

class BookViewSet(viewsets.ModelViewSet):
    queryset = Books_lib.objects.all()
    serializer_class = Booklib