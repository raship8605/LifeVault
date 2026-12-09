from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.

def home(request):
    return HttpResponse("Welcome to LifeVault - Your Personal Digital Vault!")


from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .models import UserProfile


def register(request):

    if request.method == 'POST':

        full_name = request.POST.get('full_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Check required fields
        if not all([full_name, username, email, password, confirm_password]):
            messages.error(request, "Please fill in all fields.")
            return redirect('register')

        # Check password match
        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('register')

        # Check username
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('register')

        # Check email
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('register')

        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # Create profile
        UserProfile.objects.create(
            user=user,
            full_name=full_name
        )

        messages.success(request, "Account created successfully!")
        return redirect('login')

    return render(request, 'accounts/register.html')


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        # Authenticate user
        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            # Login user
            login(request, user)

            messages.success(request, "Welcome back to LifeVault!")

            return redirect('dashboard')

        else:
            messages.error(request, "Invalid username or password.")

            return redirect('login')

    return render(request, 'accounts/login.html')


@login_required
def logout_view(request):

    logout(request)

    messages.success(request, "You have logged out successfully.")

    return redirect('login')