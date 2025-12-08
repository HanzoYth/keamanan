import random
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
from .models import OTP

def send_otp_email(email):
    # Buat kode OTP 6 digit
    code = str(random.randint(100000, 999999))

    # Simpan OTP ke database
    otp = OTP.objects.create(
        email=email,
        code=code,
        expires_at=timezone.now() + timedelta(minutes=5)
    )

    # Isi email
    subject = "Kode OTP Verifikasi Anda"
    message = f"Kode OTP Anda adalah: {code}\nKode berlaku selama 5 menit."

    # Kirim email
    send_mail(
        subject,
        message,
        "hanzoziu9@gmail.com",  # harus sama dengan EMAIL_HOST_USER
        [email],
        fail_silently=False,
    )

    return code
