from django.shortcuts import render, redirect
from django.http import HttpResponse
from .utils import send_otp_email
from .models import OTP
from django.contrib.auth import login,get_user_model

def send_otp_view(request, user):
    send_otp_email(user.email)
    request.session["otp_email"] = user.email
    request.session["otp_user_id"] = user.id  
    return redirect("/verifikasi/otp/")



def verify_otp_view(request):
    if request.method == "POST":
        user_input = request.POST.get("otp")
        email = request.session.get("otp_email")
        user_id = request.session.get("otp_user_id")

        try:
            otp_obj = OTP.objects.filter(email=email, is_used=False).latest("created_at")
        except OTP.DoesNotExist:
            return HttpResponse("OTP tidak ditemukan.")

        if otp_obj.is_valid() and otp_obj.code == user_input:
            otp_obj.is_used = True
            otp_obj.save()

            # Ambil user dari ID
            User = get_user_model()
            user = User.objects.get(id=user_id)

            # Login user secara resmi
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')  # backend wajib kalau banyak backend

            request.session.set_expiry(600)  # 10 menit
            
            # Redirect berdasarkan role
            if user.is_superuser:
                return redirect("/dashboard_super/")
            elif user.is_staff:
                return redirect("/dashboard_admin/")
            else:
                return redirect("/dashboard_user/")
        else:
            return HttpResponse("OTP Salah atau Kadaluwarsa.")

    return render(request, "otp.html")
