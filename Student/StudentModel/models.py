from django.db import models
# from Pydantic import BaseModels

class Student(models.Models):
    StudentID = models.CharField(max_length=100)
    Name = models.TextField(max_length=100)
    Email = models.EmailField()
    Course = models.TextField(max_length=100)

models
