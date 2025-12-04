from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task, Profile
from .forms import TaskForm, SignUpForm
from django.utils import timezone
from django.contrib.auth import login

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('tasks:home')
    else:
        form = SignUpForm()
    return render(request, 'tasks/signup.html', {'form': form})

@login_required
def home(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    profile = request.user.profile
    form = TaskForm()
    context = {'tasks': tasks, 'profile': profile, 'form': form}
    return render(request, 'tasks/home.html', context)

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
    return redirect('tasks:home')

@login_required
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if not task.done:
        task.done = True
        task.done_at = timezone.now()
        task.save()
        profile = request.user.profile
        profile.add_xp(task.points)  
    else:
        task.done = False
        task.done_at = None
        task.save()
       
    return redirect('tasks:home')

@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
    return redirect('tasks:home')
