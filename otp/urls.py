from django.urls import path
from . import views
urlpatterns = [
    path('otp/',views.verify_otp_view)
]
