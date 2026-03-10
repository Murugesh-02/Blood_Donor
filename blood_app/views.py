from django.shortcuts import render, redirect
from .models import Donor
from django.contrib.auth import login,authenticate,logout
from django.contrib import messages
from django.contrib.auth.models import User

def index(request):
    return render(request, 'index.html')

def home(request):
    blood_group = request.GET.get('blood_group')
    city = request.GET.get('city')

    donors = Donor.objects.all()

    if blood_group:
        donors = donors.filter(blood_group=blood_group)

    if city:
        donors = donors.filter(city__icontains=city)

    return render(request, 'home.html', {'donors': donors})


def add_donor(request):
    if request.method == "POST":
        name = request.POST['name']
        phone = request.POST['phone']
        city = request.POST['city']
        blood_group = request.POST['blood_group']

        Donor.objects.create(
            name=name,
            phone=phone,
            city=city,
            blood_group=blood_group
        )

        return redirect('user_dashboard')

    return render(request, 'add_donor.html')

# Create your views here.
# def home(request):
#     return render(request, 'home.html')

def register(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'register.html')

def user_dashboard(request):
     blood_group = request.GET.get('blood_group')
     city = request.GET.get('city')

     donors = Donor.objects.all()

     if blood_group:
        donors = donors.filter(blood_group=blood_group)

     if city:
        donors = donors.filter(city__icontains=city)
     return render(request, 'user_dashboard.html', {'donors': donors})

def user_login(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # Check if admin (superuser or staff)
            if user.is_superuser or user.is_staff:
                return redirect('home')  # Admin home page
            else:
                return redirect('user_dashboard')  # Normal user dashboard
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')

from django.shortcuts import render, get_object_or_404, redirect
from .models import Donor

def update_donor(request, id):
    donor = get_object_or_404(Donor, id=id)

    if request.method == "POST":
        donor.name = request.POST.get('name')
        donor.blood_group = request.POST.get('blood_group')
        donor.city = request.POST.get('city')
        donor.save()
        return redirect('home')

    return render(request, 'update_donor.html', {'donor': donor})
from django.shortcuts import get_object_or_404, redirect, render
from .models import Donor

def delete_donor(request, id):
    donor = get_object_or_404(Donor, id=id)

    if request.method == "POST":
        donor.delete()
        return redirect('home')

    return render(request, 'delete_confirm.html', {'donor': donor})