from django.db import models


class Books(models.Model):
    Book_name=models.CharField(max_length=300)
    Author_name=models.CharField(max_length=200)
    price=models.IntegerField()
# Create your models here.
