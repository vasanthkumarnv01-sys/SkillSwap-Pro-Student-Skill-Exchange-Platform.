from swaps.models import SwapRequest

def pending_request_count(request):
    if not request.user.is_authenticated:
        return {"pending_request_count": 0}
    return {"pending_request_count": SwapRequest.objects.filter(receiver=request.user, status="Pending").count()}
