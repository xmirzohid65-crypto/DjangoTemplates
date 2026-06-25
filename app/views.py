from django.shortcuts import render
from .models import Todo

def home(request):
    todos = Todo.objects.all()
    context = {
        "todos":todos,
    }
    return render(request, 'app/home.html', context=context)