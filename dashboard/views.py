from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from services.models import Service
from bookings.models import Booking

@login_required
def dashboard_view(request):
    # If provider -> show services & bookings they received
    if request.user.user_type == "provider":
        services = Service.objects.filter(provider=request.user)
        bookings = Booking.objects.filter(service__provider=request.user)
    else:  # If customer -> show their bookings
        services = None
        bookings = Booking.objects.filter(customer=request.user)

    context = {
        "services": services,
        "bookings": bookings,
    }
    return render(request, "dashboard.html", context)
