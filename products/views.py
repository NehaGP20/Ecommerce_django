from django.http import JsonResponse
from django.shortcuts import render

# Create your views here.

def hello_world(request):
    print(request.method)
    return JsonResponse({'message': 'Hello, world!'})

def hello_neha(request, username):
    return JsonResponse({'message': f'Hello, {username}!'})