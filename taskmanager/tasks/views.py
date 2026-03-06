from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Task

# def home(request):
#     return render(request, 'tasks/home.html')

def home(request):
    if request.user.is_authenticated:
        total_tasks = Task.objects.filter(user=request.user).count()
        todo_tasks = Task.objects.filter(user=request.user, status='TODO').count()
        inprogress_tasks = Task.objects.filter(user=request.user, status='INPROGRESS').count()
        done_tasks = Task.objects.filter(user=request.user, status='DONE').count()
        
        context = {
            'total_tasks': total_tasks,
            'todo_tasks': todo_tasks,
            'inprogress_tasks': inprogress_tasks,
            'done_tasks': done_tasks,
        }
    else:
        context = {}
    return render(request, 'tasks/home.html', context)

@login_required
def task_list(request):
    # tasks = Task.objects.all().order_by('-created_at')
    # Only show tasks belonging to logged-in user
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

@login_required
def task_create(request):
    if request.method == 'POST':
        Task.objects.create(
            user=request.user,  # Add user to task
            title=request.POST['title'],
            description=request.POST.get('description', ''),
            status=request.POST.get('status', 'TODO'),
            due_date=request.POST.get('due_date') or None
        )
        return redirect('task_list')
    return render(request, 'tasks/task_form.html')

@login_required
def task_update(request, pk):
    # task = get_object_or_404(Task, pk=pk)
    # Only allow user to edit their own tasks
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.title = request.POST['title']
        task.description = request.POST.get('description', '')
        task.status = request.POST.get('status', 'TODO')
        task.due_date = request.POST.get('due_date') or None
        task.save()
        return redirect('task_list')
    return render(request, 'tasks/task_form.html', {'task': task})

@login_required
def task_delete(request, pk):
    # task = get_object_or_404(Task, pk=pk)
    task = get_object_or_404(Task, pk=pk, user=request.user)

    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})


# New views for authentication
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task_list')
    else:
        form = UserCreationForm()
    return render(request, 'tasks/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('task_list')
    else:
        form = AuthenticationForm()
    return render(request, 'tasks/login.html', {'form': form})



# Create your views here.

