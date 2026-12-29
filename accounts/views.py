from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile
from .ai_service import generate_ai_response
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

@login_required
def ai_assistant(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    teach_skills = ", ".join(profile.skills_teach.values_list("name", flat=True)) or "not added yet"
    learn_skills = ", ".join(profile.skills_learn.values_list("name", flat=True)) or "not added yet"
    answer = ""
    answer_title = ""
    question = ""
    goal = ""

    if request.method == "POST":
        mode = request.POST.get("mode", "chat")
        if mode == "roadmap":
            goal = request.POST.get("goal", "").strip()[:200]
            if goal:
                prompt = (
                    "Create a practical six-week learning roadmap. Include weekly goals, hands-on exercises, "
                    "one portfolio project, self-assessment checkpoints and free resource types. Adapt the plan "
                    "to the student's current skills. Use headings and bullets.\n"
                    f"Goal: {goal}\nCan teach: {teach_skills}\nWants to learn: {learn_skills}"
                )
                answer_title = "Your personalized six-week roadmap"
            else:
                messages.error(request, "Enter a learning goal first.")
        else:
            question = request.POST.get("question", "").strip()[:2000]
            if question:
                prompt = f"Student question: {question}\nCan teach: {teach_skills}\nWants to learn: {learn_skills}"
                answer_title = "AI tutor response"
            else:
                messages.error(request, "Type a question for the AI tutor.")

        if (goal if mode == "roadmap" else question):
            try:
                answer = generate_ai_response(
                    "You are SkillSwap AI, a friendly and accurate programming and learning coach. "
                    "Explain concepts step by step, use beginner-friendly examples, and be honest when uncertain. "
                    "Do not claim to have run code or verified external facts.",
                    prompt,
                )
            except RuntimeError as exc:
                messages.error(request, str(exc))

    return render(request, "ai_assistant.html", {
        "answer": answer, "answer_title": answer_title,
        "question": question, "goal": goal,
    })
