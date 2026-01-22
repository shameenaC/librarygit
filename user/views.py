
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
from django.shortcuts import render,redirect

# Create your views here.
# def register(request):
#     return HttpResponse('register page')
# def login(request):
#     return HttpResponse('login page')
# def logout(request):
#     return HttpResponse('logout page')

# def register(request):
#     return render(request,'register.html')
from django.views import View
from django.contrib.auth.forms import UserCreationForm
from user.forms import SignupForm


class Register(View):
    def post(self,request):
        form_instance=SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('user:login')
    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'register.html',context)

# def login(request):
#     return render(request,'login.html')
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from user.forms import LoginForm
class Login(View):
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user:
                login(request,user)
                return redirect('book:Home')
            else:
                messages.error(request, "invalid user")
                return redirect('user:login')
    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request,'login.html',context)

# def logout(request):
#     return redirect('user:login')
class Logout(View):
    def get(self,request):
        logout(request)
        return redirect('user:login')