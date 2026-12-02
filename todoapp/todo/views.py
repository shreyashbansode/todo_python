# from django.shortcuts import render,redirect,get_object_or_404
# from django.http import request,httpResponse
# # Create your views here.

from .models import Task



from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Task


def task_list(request):
    # print("hello")



    return render(request, 'todo/task_list.html', {'tasks': Task.objects.all()})



def task_create(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')

        if not title:
            error = 'Title cannot be empty'
            return render(request, 'todo/task_create.html', {'error': error})

        task = Task(
            title=title,
            description=description
        )

        task.save()

        return redirect(reverse('todo:task_list'))

    return render(request, 'todo/task_create.html')


def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        completed = request.POST.get('completed') == 'on'
        if title:
            task.title = title
            task.description = description
            task.completed = completed
            task.save()
            return redirect(reverse('todo:task_list'))
        return render(request, 'todo/task_update.html', {'task': task, 'error': 'Title cannot be empty'})
    return render(request, 'todo/task_form.html', {'task': task})


def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        task.delete()
        return redirect(reverse('todo:task_list'))
    return render(request, 'todo/task_confirm_delete.html', {'task': task})
   