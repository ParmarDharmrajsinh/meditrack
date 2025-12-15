from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User

from core.models import Medicine, Rating


# ---------------- LOGIN ----------------
def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('adminapp:dashboard')
        else:
            messages.error(request, "Invalid credentials")

    return render(request, 'adminapp/login.html')


# ---------------- DASHBOARD ----------------
@login_required
def admin_dashboard(request):
    context = {
        "total_users": User.objects.count(),
        "total_medicines": Medicine.objects.count(),
        "total_appointments": 0,
        "recent_users": User.objects.order_by('-date_joined')[:5],
    }
    return render(request, 'adminapp/admin_dashboard.html', context)


# ---------------- LOW STOCK ----------------
@login_required
def low_stock(request):
    medicines = Medicine.objects.filter(quantity__lt=5)
    return render(request, 'adminapp/low_stock.html', {
        'medicines': medicines
    })


@login_required
def restock(request, medicine_id):
    medicine = get_object_or_404(Medicine, id=medicine_id)
    medicine.quantity += 10
    medicine.save()

    messages.success(request, f"{medicine.name} restocked successfully")
    return redirect('adminapp:low_stock')


# ---------------- RATINGS (SAVE + SHOW) ----------------
@login_required
def ratings(request):
    if request.method == "POST":
        Rating.objects.create(
            name=request.POST.get("name"),
            stars=request.POST.get("stars"),
            comment=request.POST.get("comment")
        )
        return redirect('adminapp:ratings')

    ratings = Rating.objects.all().order_by('-created_at')

    return render(request, 'adminapp/ratings.html', {
        'ratings': ratings
    })


# ---------------- OTHER PAGES ----------------
@login_required
def reminder_page(request):
    return render(request, 'adminapp/reminder.html')


@login_required
def scheduled_orders(request):
    return render(request, 'adminapp/scheduled_orders.html')


@login_required
def shop_analytics(request):
    context = {
        "total_medicines": Medicine.objects.count(),
        "low_stock": Medicine.objects.filter(quantity__lt=5).count(),
        "monthly_orders": 42,  # replace later with real Order model
    }
    return render(request, 'adminapp/shop_analytics.html', context)


# ---------------- LOGOUT ----------------
def admin_logout(request):
    logout(request)
    return redirect('/')
