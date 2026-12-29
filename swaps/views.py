from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import SwapRequest

@login_required
def send_request(request, user_id):
    receiver = get_object_or_404(User, id=user_id)
    if receiver == request.user:
        messages.error(request, "You cannot send a request to yourself.")
        return redirect("browse")
    if request.method == "POST":
        offered = request.POST.get("offered", "").strip()
        requested = request.POST.get("requested", "").strip()
        if offered and requested:
            SwapRequest.objects.create(sender=request.user, receiver=receiver, skill_offered=offered, skill_requested=requested)
            messages.success(request, "Your skill exchange request was sent.")
            return redirect("browse")
        messages.error(request, "Please enter both skills.")
    return render(request, "send_request.html", {"receiver": receiver})

@login_required
def requests_page(request):
    received = SwapRequest.objects.filter(receiver=request.user).select_related("sender")
    sent = SwapRequest.objects.filter(sender=request.user).select_related("receiver")
    return render(request, "requests.html", {"received": received, "sent": sent})

@login_required
def accept_request(request, id):
    req = get_object_or_404(SwapRequest, id=id, receiver=request.user, status="Pending")
    if request.method == "POST":
        req.status = "Accepted"
        req.save(update_fields=["status"])
    return redirect("requests")

@login_required
def reject_request(request, id):
    req = get_object_or_404(SwapRequest, id=id, receiver=request.user, status="Pending")
    if request.method == "POST":
        req.status = "Rejected"
        req.save(update_fields=["status"])
    return redirect("requests")
