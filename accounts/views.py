from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from .forms import RegisterForm, LoginForm

User = get_user_model()

# -----------------------------
# REGISTER VIEW
# -----------------------------
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect('accounts:login')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


# -----------------------------
# LOGIN VIEW
# -----------------------------
def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            username_or_email = form.cleaned_data['username_or_email'].strip()
            password = form.cleaned_data['password']

            # Try as a username first
            user = authenticate(request, username=username_or_email, password=password)

            # Then try as an email
            if user is None:
                for match in User.objects.filter(email__iexact=username_or_email):
                    user = authenticate(request, username=match.username, password=password)
                    if user:
                        break

            if user:
                login(request, user)
                messages.success(request, f"Welcome back, {user.username}!")

                if user.user_type == "freelancer":
                    return redirect('jobs:freelancer_dashboard')
                elif user.user_type == "recruiter":
                    return redirect('jobs:recruiter_dashboard')

                return redirect('home')

            messages.error(request, "Invalid username/email or password.")

    else:
        form = LoginForm()

    return render(request, 'accounts/login.html', {'form': form})


# -----------------------------
# LOGOUT VIEW
# -----------------------------
def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect('accounts:login')


# -----------------------------
# HOME VIEW
# -----------------------------
def home(request):
    if request.user.is_authenticated:
        if request.user.user_type == "freelancer":
            return redirect('jobs:freelancer_dashboard')
        elif request.user.user_type == "recruiter":
            return redirect('jobs:recruiter_dashboard')

    return render(request, "home.html")


# -----------------------------
# PROFILE VIEW
# -----------------------------
@login_required
def profile_view(request):
    return render(request, "accounts/profile.html", {"user": request.user})


@login_required
def profile_edit(request):
    user = request.user

    if request.method == "POST":
        user.first_name = request.POST.get("first_name")
        user.last_name = request.POST.get("last_name")
        user.bio = request.POST.get("bio")
        user.location = request.POST.get("location")
        user.phone_number = request.POST.get("phone_number")
        user.skills = request.POST.get("skills")

        if 'profile_image' in request.FILES:
            user.profile_image = request.FILES['profile_image']

        user.save()
        messages.success(request, "Profile updated successfully!")
        return redirect("accounts:profile")

    return render(request, "accounts/profile_edit.html")
def jobs_page(request):
    return render(request, "jobs.html")

def freelancer_dashboard(request):
    return render(request, "freelancer-dashboard.html")

def recruiter_dashboard(request):
    return render(request, "recruiter-dashboard.html")

def apply_job(request):
    return render(request, "apply-job.html")

def post_job(request):
    return render(request, "post-job.html")

def admin_dashboard(request):
    return render(request, "admin-dashboard.html")