from django.shortcuts import render
from django.http import HttpResponse

def hello_world(request):
    return(HttpResponse("Hello World from Django!"))

# Create your views here.
