from django.http import HttpResponse
from .models import User, Task
from django.contrib.auth.hashers import check_password, make_password
from django.shortcuts import render, redirect

def home(request):
    return HttpResponse("Hello, Django is working!")

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = User.objects.get(username=username)

            if check_password(password, user.password):
                request.session['username'] = user.username
                return redirect('dashboard')
            else:
                return render(request, "login.html", {"error": "Invalid credentials"})

        except User.DoesNotExist:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")
def dashboard(request):
    username = request.session.get('username')

    if not username:
        return redirect('login')

    return render(request, "dashboard.html", {"username": username})

def logout_view(request):
    request.session.flush()   # clears session
    return redirect('login')

def register_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, "register.html", {"error": "User already exists"})

        hashed_password = make_password(password)

        User.objects.create(
            username=username,
            password=hashed_password
        )

        return redirect('login')

    return render(request, "register.html")

def tasks(request):
    username = request.session.get("username")

    if not username:
        return redirect("login")

    task_list = Task.objects.all()
    return render(request, "tasks.html", {"tasks": task_list})


def add_task(request):
    if request.method == "POST":
        title = request.POST.get("title")
        Task.objects.create(title=title)

    return redirect("tasks")