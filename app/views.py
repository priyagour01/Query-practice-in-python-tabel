from django.shortcuts import render
from django.http import HttpResponse
# from .models import Student
from .models import Student as S
# from .models import *

# Create your views here.

## data create.
# def home(req0):
#     data = Student.objects.create(Name="Sonal",Email="sonal@gmail.com",City="Shahganj")
#     return HttpResponse(data)

# Data Read  From Database
# def home(req):
#     data = S.objects.all()
#     return HttpResponse(data)

# def home(req):
#     data = S.objects.filter(Name="Sonal")
#     return HttpResponse(data)

# def home(req):
#     data = S.objects.all()
#     return render(req,'home.html',{'x':data})

def home(req):
    data = S.objects.all()
    return render(req,'home1.html',{'x':data})