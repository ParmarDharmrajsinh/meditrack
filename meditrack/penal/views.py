from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from core.models import Medicine

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user and user.is_staff:
            login(request, user)
            return redirect('adminapp:dashboard')
        else:
            messages.error(request, "Invalid admin credentials")

    return render(request, 'adminapp/login.html')


@login_required
def admin_dashboard(request):
    context = {
        'total_users': User.objects.count(),
        'total_medicines': Medicine.objects.count(),
        'total_appointments': 0
    }
    return render(request, 'adminapp/dashboard.html', context)


@login_required
def low_stock(request):
    return render(request, 'adminapp/low_stock.html')


@login_required
def ratings(request):
    return render(request, 'adminapp/ratings.html')


@login_required
def schedule(request):
    return render(request, 'adminapp/schedule.html')


@login_required
def reminder(request):
    return render(request, 'adminapp/reminder.html')


@login_required
def shops(request):
    return render(request, 'adminapp/shops.html')


def admin_logout(request):
    logout(request)
    return redirect('/')
