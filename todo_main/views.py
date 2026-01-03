from django.shortcuts import render
from django.http import HttpResponse
from todo.models import Task

def home(request):
    # return HttpResponse("Hello, welcome to the ToDo home page!")
    tasks = Task.objects.filter(is_completed=False).order_by('-updated_at')
    
    completed_tasks = Task.objects.filter(is_completed=True).order_by('-updated_at')

    context = {
        'tasks': tasks,
        'completed_tasks': completed_tasks
    }

    return render(request, 'home.html', context)