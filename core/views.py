from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import User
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

from django.contrib.auth.hashers import make_password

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