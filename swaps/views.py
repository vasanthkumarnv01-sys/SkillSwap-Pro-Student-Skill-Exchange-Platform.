from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.http import require_POST
from .models import SwapRequest

@login_required
def send_request(request, user_id):
    receiver = get_object_or_404(User, id=user_id)
    if receiver == request.user:
        return redirect("browse")
    if request.method == "POST":
        offered = request.POST.get("offered", "").strip()
        requested = request.POST.get("requested", "").strip()
        if offered and requested:
            SwapRequest.objects.create(
                sender=request.user,
                receiver=receiver,
                skill_offered=offered,
                skill_requested=requested,
            )
            return redirect("browse")
    return render(request, "send_request.html", {"receiver": receiver})

@login_required
def requests_page(request):
    received = SwapRequest.objects.filter(receiver=request.user).select_related("sender").order_by("-created")
    sent = SwapRequest.objects.filter(sender=request.user).select_related("receiver").order_by("-created")
    return render(request, "requests.html", {"received": received, "sent": sent})

@login_required
@require_POST
def accept_request(request, id):
    swap = get_object_or_404(SwapRequest, id=id, receiver=request.user)
    swap.status = "Accepted"
    swap.save(update_fields=["status"])
    return redirect("requests")

@login_required
@require_POST
def reject_request(request, id):
    swap = get_object_or_404(SwapRequest, id=id, receiver=request.user)
    swap.status = "Rejected"
    swap.save(update_fields=["status"])
    return redirect("requests")
