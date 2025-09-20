from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from services.models import Service
from .models import Booking
from .forms import BookingForm

@login_required
def booking_create(request, service_id):
    service = get_object_or_404(Service, id=service_id)
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user
            booking.service = service
            booking.save()
            return redirect("booking_list")
    else:
        form = BookingForm()
    return render(request, "booking_form.html", {"form": form, "service": service})

@login_required
def booking_list(request):
    if request.user.user_type == "provider":
        bookings = Booking.objects.filter(service__provider=request.user)
    else:
        bookings = Booking.objects.filter(customer=request.user)
    return render(request, "booking_list.html", {"bookings": bookings})


@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    return render(request, "booking_detail.html", {"booking": booking})




