from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Task
from django.shortcuts import get_object_or_404
# Create your views here.
def index(request):
    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Task.objects.create(title=title)
            return redirect("index")

    tasks = Task.objects.all()
    return render(request, "tasks/index.html", {'tasks':tasks})

def complete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.completed = True
    task.save()
    return redirect('index')

def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect("index")