from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth import update_session_auth_hash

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

        # Validate password strength
        try:
            validate_password(password)
        except ValidationError as e:
            for error in e.messages:
                messages.error(request, error)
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


@login_required
def profile(request):

    user_profile, created = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={'full_name': request.user.username}
    )

    if request.method == 'POST':

        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')

        if not full_name or not email:
            messages.error(request, "Name and email are required.")
            return redirect('profile')

        if User.objects.filter(email=email).exclude(
            id=request.user.id
        ).exists():
            messages.error(request, "Email already exists.")
            return redirect('profile')

        user_profile.full_name = full_name
        user_profile.phone = phone
        user_profile.save()

        request.user.email = email
        request.user.save()

        messages.success(request, "Profile updated successfully!")

        return redirect('profile')

    return render(
        request,
        'accounts/profile.html',
        {'profile': user_profile}
    )



@login_required
def change_password(request):

    if request.method == 'POST':

        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        # Check current password
        if not request.user.check_password(current_password):
            messages.error(request, "Current password is incorrect.")
            return redirect('change_password')

        # Check new password match
        if new_password != confirm_password:
            messages.error(request, "New passwords do not match.")
            return redirect('change_password')

        # Validate new password strength
        try:
            validate_password(new_password, user=request.user)
        except ValidationError as e:
            for error in e.messages:
                messages.error(request, error)
            return redirect('change_password')

        # Set new password
        request.user.set_password(new_password)
        request.user.save()

        # Keep user logged in
        update_session_auth_hash(request, request.user)

        messages.success(request, "Password changed successfully!")
        return redirect('profile')

    return render(request, 'accounts/change_password.html')
