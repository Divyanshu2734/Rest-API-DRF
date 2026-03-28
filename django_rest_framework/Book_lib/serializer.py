from rest_framework import serializers
from .models import Books_lib


class Booklib(serializers.ModelSerializer):
    class Meta:
        model = Books_lib
        fields = '__all__'
