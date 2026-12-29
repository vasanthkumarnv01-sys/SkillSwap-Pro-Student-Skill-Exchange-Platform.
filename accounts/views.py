from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile
from skills.models import Skill

def home(request):
    return render(request, "home.html")

def register_user(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        if not username or not password:
            messages.error(request, "Enter a username and password.")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "That username is already taken.")
        else:
            user = User.objects.create_user(username=username, password=password)
            Profile.objects.create(user=user)
            messages.success(request, "Account created. Please log in.")
            return redirect("login")
    return render(request, "register.html")

def login_user(request):
    if request.method == "POST":
        user = authenticate(request, username=request.POST.get("username", ""), password=request.POST.get("password", ""))
        if user is not None:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Invalid username or password.")
    return render(request, "login.html")

def logout_user(request):
    logout(request)
    return redirect("home")

@login_required
def profile(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    skills = Skill.objects.all()
    if request.method == "POST":
        profile.bio = request.POST.get("bio", "").strip()
        profile.save()
        profile.skills_teach.set(request.POST.getlist("teach"))
        profile.skills_learn.set(request.POST.getlist("learn"))
        messages.success(request, "Profile updated.")
        return redirect("profile")
    return render(request, "profile.html", {"profile": profile, "skills": skills})

@login_required
def browse_users(request):
    skill_query = request.GET.get("skill", "").strip()
    users = Profile.objects.exclude(user=request.user).select_related("user").prefetch_related("skills_teach", "skills_learn")
    if skill_query:
        users = users.filter(skills_teach__name__icontains=skill_query).distinct()
    return render(request, "browse.html", {"users": users, "skill_query": skill_query})

@login_required
def dashboard(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    incoming = request.user.received_requests.select_related("sender").order_by("-created")
    outgoing = request.user.sent_requests.select_related("receiver").order_by("-created")
    matches = Profile.objects.exclude(user=request.user).filter(
        skills_teach__in=profile.skills_learn.all()
    ).select_related("user").prefetch_related("skills_teach", "skills_learn").distinct()[:6]
    context = {
        "profile": profile,
        "incoming_pending": incoming.filter(status="Pending").count(),
        "sent_count": outgoing.count(),
        "teach_count": profile.skills_teach.count(),
        "learn_count": profile.skills_learn.count(),
        "matches": matches,
        "recent_requests": incoming[:4],
    }
    return render(request, "dashboard.html", context)
