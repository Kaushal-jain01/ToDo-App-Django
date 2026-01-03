from django.shortcuts import redirect, get_object_or_404, render
from django.http import HttpResponse
from .models import *

# Create your views here.
def addTask(request):
    if request.method == "POST":
        task = request.POST['task']
        print(f"Task: {task} added.")

        Task.objects.create(task=task)
    return redirect('home')


def markAsDone(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = True
    task.save()

    print(f"Task: {task} marked as Done.")
    return redirect('home')

def markAsUndone(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = False
    task.save()

    print(f"Task: {task} marked as Undone.")
    return redirect('home')


def editTask(request, pk):
    task_to_edit = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        updated_task = request.POST['updated_task']

        task_to_edit.task = updated_task
        task_to_edit.save()

        print(f"Task: {task_to_edit} updated.")
        return redirect('home')
    else:  
        # Handling Get Request
        context = {
            'task_to_edit': task_to_edit
        }
        return render(request, 'edit_task.html', context)
    
def deleteTask(request, pk):
    task_to_delete = get_object_or_404(Task, pk=pk)
    
    task_to_delete.delete()
    print(f"Task {task_to_delete} deleted.")

    return redirect('home')