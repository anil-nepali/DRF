from django.shortcuts import render
from django.http import JsonResponse

# Create your views here.
def studentsview(request):
    students={
        'ide':'1',
        'name':'John',
        'college':"Everest"
    }
    return JsonResponse(students)
    