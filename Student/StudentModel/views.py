from django.shortcuts import render, requests, HTTPExceptions
from django.db import models
from Pydantic import BaseModels

class Create(models.Models):
    StudentID : object
    Name : str
    Email : object
    Course : str

c = Create()

def add_Student(Create):
    StudentID : object
    Name : str
    Email : object
    Course : str
    

def get_Student(Create,StudentID:object):
    get_Student.Create.get('ID=')
    if 'ID' == StudentID:
        return StudentID
    
def Update_Student(Create,StudentID:object):
    data = Create.dict()
    Update_Student.get('ID=')
    if 'ID' == StudentID:
        'ID' == 

def delete_Student(models,render,requests):
    