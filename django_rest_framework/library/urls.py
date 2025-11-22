from django.urls import path
from . import views
urlpatterns = [
   
    path("library/",views.Book.as_view()),

    path("library/<int:pk>",views.Bookdetails.as_view()),
]
