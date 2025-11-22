from django.urls import path
from . import views
from . import models
urlpatterns = [
   

    path("emp/",views.Employees.as_view()),
    path("emp/<int:pk>",views.Empdetails.as_view()),
]
