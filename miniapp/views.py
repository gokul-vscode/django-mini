# from django.shortcuts import render
from django.shortcuts import render,redirect
from .models import*
from .views import*
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import json

# Create your views here.
def index_page(request):
    return render (request,'index.html')
def product_page (request):
    return render (request,'products.html')


def get_product(request):
    product_info = ProductDetailTable.objects.all()
    return render(request, 'products.html', {'products': product_info})

def signin_page(request):
    return render(request,'signin.html')


def login_page(request):
    return render(request,'login.html')



def signin_handler(request):
    if request.method == "POST":
        firstname = request.POST.get("firstname")
        lastname = request.POST.get("lastname")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return render(request, 'signin.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'signin.html', {'error': 'Username already exists'})

        if User.objects.filter(email=email).exists():
            return render(request, 'signin.html', {'error': 'Email already exists'})

        user = User.objects.create_user(
            first_name=firstname,
            last_name=lastname,
            username=username,
            email=email,
            password=password
        )
        user.save()
        return redirect('homepage')  # After signup, go to login page

    return redirect('signin')


def login_handler(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user_obj = User.objects.get(email=email)
            user = authenticate(request, username=user_obj.username, password=password)
            if user is not None:
                login(request, user)
                return redirect('product')
            else:
                return render(request, 'login.html', {'error': 'Invalid credentials'})
        except User.DoesNotExist:
            return render(request, 'login.html', {'error': 'User does not exist'})

    return redirect('login')