from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Medicine, Store
from django.shortcuts import render, get_object_or_404


# ---------------- HOME ----------------
def home(request):
    return render(request, "core/home.html")


from .models import Store
def edit_store(request, id):
    store = get_object_or_404(Store, id=id)

    if request.method == "POST":
        store.name = request.POST.get("name")
        store.save()
        return redirect('stores')

    return render(request, 'core/edit_store.html', {'store': store})

# ---------------- LOGIN ----------------
def login_user(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email)
            user = authenticate(username=user.username, password=password)

            if user:
                login(request, user)
                return redirect('adminapp:dashboard')
            else:
                messages.error(request, "Invalid password")
        except User.DoesNotExist:
            messages.error(request, "Email not found")

    return render(request, "core/login.html")


# ---------------- REGISTER ----------------
def register_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        # Check empty username
        if not username:
            messages.error(request, "Username cannot be empty")
            return redirect('register')

        if not email:
            messages.error(request, "Email cannot be empty")
            return redirect('register')

        if not password:
            messages.error(request, "Password cannot be empty")
            return redirect('register')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        # Check email exists
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('register')

        # Create user
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(request, "Account created successfully!")
        return redirect('adminapp:login')

    return render(request, "core/register.html")


# ---------------- LOGOUT ----------------
def logout_user(request):
    logout(request)
    return redirect('login')


# ---------------- MEDICINES ----------------
def medicines(request):
    meds = Medicine.objects.all()
    return render(request, "core/medicines.html", {"medicines": meds})


def add_medicine(request):
    if request.method == "POST":
        Medicine.objects.create(
            name=request.POST.get("name"),
            dosage=request.POST.get("dosage"),
            frequency=request.POST.get("frequency"),
            quantity=request.POST.get("quantity"),
            expiry_date=request.POST.get("expiry_date"),
        )
        return redirect("medicines")

    return render(request, "core/add_medicine.html")


def edit_medicine(request, mid):
    med = Medicine.objects.get(id=mid)

    if request.method == "POST":
        med.name = request.POST.get("name")
        med.dosage = request.POST.get("dosage")
        med.frequency = request.POST.get("frequency")
        med.quantity = request.POST.get("quantity")
        med.expiry_date = request.POST.get("expiry_date")
        med.save()
        return redirect("medicines")

    return render(request, "core/edit_medicine.html", {"med": med})


def delete_medicine(request, mid):
    Medicine.objects.get(id=mid).delete()
    return redirect("medicines")


# ---------------- STORES ----------------
def stores(request):
    stores = Store.objects.all()
    return render(request, "core/stores.html", {"stores": stores})


def add_store(request):
    if request.method == "POST":
        Store.objects.create(
            name=request.POST.get("name"),
            location=request.POST.get("location"),
            contact=request.POST.get("contact"),
        )
        return redirect("stores")

    return render(request, "core/add_store.html")


def edit_store(request, sid):
    store = Store.objects.get(id=sid)

    if request.method == "POST":
        store.name = request.POST.get("name")
        store.location = request.POST.get("location")
        store.contact = request.POST.get("contact")
        store.save()
        return redirect("stores")

    return render(request, "core/edit_store.html", {"store": store})


def delete_store(request, sid):
    store = Store.objects.get(id=sid)
    store.delete()
    return redirect("stores")

def home(request):
    return render(request, "core/home.html")

def about(request):
    return render(request, "core/about.html")

def concat(request):
    return render(request, "core/concat.html")