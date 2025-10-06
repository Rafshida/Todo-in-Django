
from django.shortcuts import render, redirect
from django import forms
from django.views import*


class TaskForm(forms.Form):
    title = forms.CharField(label="Task", max_length=100)

def todo_list(request):
    if 'tasks' not in request.session:
        request.session['tasks'] = []

    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            tasks = request.session['tasks']
            tasks.append(form.cleaned_data['title'])
            request.session['tasks'] = tasks
            return redirect('todo_list')
    else:
        form = TaskForm()

    return render(request, 'todo.html', {
        'form': form,
        'tasks': request.session['tasks'],
    })

def delete_task(request, index):
    tasks = request.session.get('tasks', [])
    if 0 <= index < len(tasks):
        tasks.pop(index)
        request.session['tasks'] = tasks
    return redirect('todo_list')
