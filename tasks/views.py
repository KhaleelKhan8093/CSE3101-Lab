from django.shortcuts import get_object_or_404, redirect, render

from .forms import TodoForm
from .models import Todo


def task_list(request):
    return render(request, "tasks/task_list.html", {"tasks": Todo.objects.all()})


def task_detail(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    return render(request, "tasks/task_detail.html", {"task": task})


def task_create(request):
    form = TodoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        task = form.save()
        return redirect("tasks:detail", pk=task.pk)
    return render(request, "tasks/task_form.html", {"form": form})


def task_update(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    # Binding to the instance updates this record instead of adding a new one.
    form = TodoForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("tasks:detail", pk=pk)
    # A failed validation can alter the instance, so reload the saved title.
    task = Todo.objects.get(pk=pk)
    return render(request, "tasks/task_form.html", {"form": form, "task": task})


def task_delete(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("tasks:list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
