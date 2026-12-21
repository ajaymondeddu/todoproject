from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
# Create your views here.






def Todo_form(request):
    if request.method == 'POST':
        new_title = request.POST.get('title')
        if new_title:
            Task.objects.create(title = new_title)
        return redirect('todo')
    titles = Task.objects.all()    
    return render(request, 'todo.html', { 'titles':titles })


def update_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
        new_title = request.POST.get('title')
        if new_title:
            task.title = new_title
            task.save()
        return redirect('todo')
    titles = Task.objects.all()
    return render(request, 'todo.html', { 'titles':titles, 'edit_id' : id })



def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('todo')


