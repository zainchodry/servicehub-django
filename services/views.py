from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Service
from .forms import ServiceForm
from django.contrib import messages


@login_required
def service_list(request):
    services = Service.objects.all()
    return render(request, "service_list.html", {"services": services})


@login_required
def service_detail(request, pk):
    service = get_object_or_404(Service, pk=pk)
    return render(request, "service_detail.html", {"service": service})


@login_required
def service_create(request):
    if request.method == "POST":
        form = ServiceForm(request.POST)
        if form.is_valid():
            service = form.save(commit=False)
            service.provider = request.user
            service.save()
            messages.success(request, "Service Were Created Successfully")
            return redirect("service_list")
    else:
        form = ServiceForm()
    return render(request, "service_form.html", {"form": form})
