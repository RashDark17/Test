from django.shortcuts import render, requests, HTTPExceptions
from django.db import models
from Pydantic import BaseModels

class BaseModels(models.Models):
    StudentID : object
    Name : object
    Email : object
    Course : object

def add_Student(BaseModels):
    add_Student.create(id:{StudentID},
                       name:{Name},
                       email:{Email},
                       course:{Course})
    
    
    
def get_Student(models,render,requests):
    requests.get()

def Update_Student(models,render,requests):
    

def delete_Student(models,render,requests):