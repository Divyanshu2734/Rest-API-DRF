from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet

router = DefaultRouter()
router.register('lib_book', BookViewSet, basename='')

urlpatterns = [
    path('', include(router.urls)),
]