from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/',views.My_login),
    path('register/',views.My_register),
    path('dashboard_user/',views.My_dashboard_user),
    path('dashboard_admin/',views.My_dashboard_admin),
    path('dashboard_super/',views.My_dashboard_super_admin),
    path('tambah/',views.My_tambah_pengumuman),
    path('logout/',views.My_logout),
    path('edit/',include("pengumuman.urls")),
    path('hapus/',include("pengumuman.urls")),
    path('detail/',views.My_detail),
    path('ubah/<int:id>/',views.jadikan_admin),
    path('verifikasi/',include("otp.urls")),
]
