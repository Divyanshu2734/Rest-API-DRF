from django.shortcuts import render
from django.http import JsonResponse
from .models import Books
from .serializer import BookSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import mixins, generics


#Api development via using mixins 

#get , post
class Book(mixins.ListModelMixin , mixins.CreateModelMixin , generics.GenericAPIView):
    queryset=Books.objects.all()
    serializer_class = BookSerializer

    def get(self,request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class Bookdetails(mixins.RetrieveModelMixin,mixins.UpdateModelMixin , mixins.DestroyModelMixin , generics.GenericAPIView):
    #mixins.RetrieveModelMixin is used for primary keys fetch
    queryset=Books.objects.all()
    serializer_class = BookSerializer

    def get(self, request, pk):
        return self.retrieve(request,pk)
    
    def put(self, request,pk):
        return self.update(request , pk)
    
    def delete(self , request ,pk):
        return self.destroy(request,pk)
    

    
    