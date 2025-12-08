from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('data/<int:id>/',views.edit_pengumuman),
    path('hdata/<int:id>/',views.hapus_pengumuman),
]
