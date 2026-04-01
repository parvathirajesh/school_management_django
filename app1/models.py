from django.contrib.auth.models import User
from django.db import models

# Create your models here.

class School(models.Model):
    name = models.CharField(max_length=20)
    location = models.CharField(max_length=20)
    principle = models.CharField(max_length=20)

    def __str__(self):
        return self.name


class Student(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    place = models.CharField(max_length=20)
    school = models.ForeignKey(School,on_delete=models.CASCADE,related_name='students')
    user = models.OneToOneField(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.name



