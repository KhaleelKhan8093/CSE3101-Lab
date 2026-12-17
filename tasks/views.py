from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo
from .forms import TodoForm


def task_list(request):
    tasks = Todo.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


def task_detail(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    return render(request, 'tasks/task_detail.html', {'task': task})


def task_create(request):
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tasks:list')
    else:
        form = TodoForm()

    return render(request, 'tasks/task_form.html', {'form': form})


def task_update(request, pk):
    task = get_object_or_404(Todo, pk=pk)

    if request.method == 'POST':
        # instance=task updates the old record instead of making a new one
        form = TodoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('tasks:detail', pk=task.pk)
    else:
        form = TodoForm(instance=task)

    return render(request, 'tasks/task_form.html', {'form': form, 'task': task})


def task_toggle(request, pk):
    # runs when the checkbox on the list page is clicked
    task = get_object_or_404(Todo, pk=pk)

    if request.method == 'POST':
        task.completed = not task.completed
        task.save()

    return redirect('tasks:list')


def task_delete(request, pk):
    task = get_object_or_404(Todo, pk=pk)

    # only delete on POST, a GET just shows the confirm page
    if request.method == 'POST':
        task.delete()
        return redirect('tasks:list')

    return render(request, 'tasks/task_confirm_delete.html', {'task': task})
