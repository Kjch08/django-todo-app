from django.shortcuts import render,redirect
from .models import Todo
from .forms import TodoForm


# Create your views here.
def todo_list(request):
    todos = Todo.objects.all()
    form = TodoForm()
    
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo_list')
    return render(request, 'todo.html', {
        'form': form,
        'todos': todos
    })
    
def delete_todo(request, id):
    todo = Todo.objects.get(id=id)
    todo.delete()
    return redirect('todo_list')

def edit_todo(request, id):
    todo = Todo.objects.get(id=id)

    if request.method == 'POST':
        todo.title = request.POST.get('title')
        todo.completed = True if request.POST.get('completed') == 'on' else False
        todo.save()
        return redirect('todo_list')

    return render(request, 'edit.html', {'todo': todo})
def toggle_complete(request, id):
    todo = Todo.objects.get(id=id)

    if request.method == 'POST':
        todo.completed = not todo.completed
        todo.save()

    return redirect('todo_list')
