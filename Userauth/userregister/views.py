from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout


# Create your views here.

def register(request):
    
    if request.method=='POST':
        userName=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        confirm_password=request.POST['confirm_password']
        
        if password == confirm_password:
            if User.objects.filter(username=userName).exists():
                messages.error(request,'Username already exists')
            
            elif User.objects.filter(email=email).exists():
                messages.error(request,'email already exists') 
                
            else:
                user=User.objects.create_user(username=userName,email=email,password=password)  
                user.save()
                messages.success(request,'Account created sucessfully')
                return redirect('login')
        else:
            messages.error(request,'password do not match')
        
    
    return render(request,'register.html')

def user_login(request):
    
    if request.method =='POST':
        username=request.POST['username']
        password=request.POST['password']
        
        user=authenticate(request,username=username,password=password)
        
        if user is not None:
            login(request,user)
            return redirect('profile')
        else:
            messages.error(request,'Invalid name or password')
    
    return render(request,'login.html')


def user_logout(request):
    
    logout(request)
    messages.success(request,'loggouted sucessfully')
    return redirect('login')

def profile(request):
    
    if not request.user.is_authenticated:
        return redirect('login.html')
    
    return render(request,'profile.html',{'user':request.user})



