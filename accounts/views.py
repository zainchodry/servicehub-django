from django.shortcuts import render, redirect
from . models import *
from . forms import *
from django.contrib import messages
from django.views import View
from django.contrib.auth import logout as auth_logout


class RegisterView(View):
    def get(self, request):
        form = RegisterForm()
        context = {
            "form":form
        }
        return render(request, "register.html", context)
    

    def post(self, request):
        if request.method == 'POST':
            form = RegisterForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Accounts Were Created Successfully")
                return redirect("login")
            else:
                messages.error(request, "Invalid Form")
                return redirect("register")
        form = RegisterForm()
        context = {
            "form":form
        }
        return render(request,"register.html", context)
    



def logout(request):
    auth_logout(request)
    messages.success(request, "You Logout Successfully")
    return redirect("login")


