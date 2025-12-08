from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect,get_object_or_404
from django.http import HttpResponse 
from django.contrib.auth.decorators import login_required
import re
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from pengumuman.models import Pengumuman
import otp.views as op

def My_register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if not re.match(r'^[A-Za-z0-9_]+$', username):
            messages.error(request, "Username hanya boleh huruf, angka, dan _")
            return redirect("/register/")
        
        if not re.match(r'^[\w\.-]+@gmail\.com+$', email):
            messages.error(request, "Format email tidak valid")
            return redirect("/register/")


        if User.objects.filter(username=username).exists():
            messages.error(request, "Username sudah dipakai")
            return redirect("/register/")
    
        try:
            validate_password(password)
        except ValidationError as e:
            messages.error(request,e.messages[0])
            return redirect('/register')


        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Registrasi berhasil! Silakan login.")
        return redirect("/login/")

    return render(request, "register.html")

def My_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            return op.send_otp_view(request,user)
        else:
            messages.error(request, "Username atau password salah.")
            return redirect("/login/")

    return render(request, "login.html")

@login_required(login_url='/login/')
def My_logout(request):
    logout(request)
    return redirect("/login/")


@login_required(login_url='/login/')
def My_dashboard_user(request):
    data = Pengumuman.objects.all()
    return render(request,"user_dashboard.html",{"data" : data})

@login_required(login_url='/login/')
def My_dashboard_admin(request):
    data = Pengumuman.objects.all()
    return render(request,"admin_dashboard.html",{"data" : data})

@login_required(login_url='/login/')
def My_dashboard_super_admin(request):
    data = User.objects.all()
    return render(request,"superadmin_dashboard.html",{"data" : data})


@login_required(login_url='/login/')
def My_tambah_pengumuman(request):
    if request.method == "POST":
        judul = request.POST.get("judul")
        isi = request.POST.get("isi")
        
        Pengumuman.objects.create(judul=judul,isi=isi)    
        return redirect('/dashboard_user/')
    return render(request,"add.html")


def My_detail(request):
    data = Pengumuman.objects.all()
    return render(request,"detail.html",{"data" : data})

def jadikan_admin(request,id):
    data = get_object_or_404(User,id=id)
    data.is_staff = True
    data.save()
    return redirect('/dashboard_super/')