from django.shortcuts import render, get_object_or_404, redirect
from .models import Pengumuman
from .forms import PengumumanForm

def edit_pengumuman(request, id):
    pengumuman = get_object_or_404(Pengumuman, id=id)

    if request.method == "POST":
        form = PengumumanForm(request.POST, instance=pengumuman)
        if form.is_valid():
            form.save()
            return redirect("/dashboard_user/") 
    else:
        form = PengumumanForm(instance=pengumuman)

    return render(request, "edit.html", {"form": form})


def hapus_pengumuman(request,id):
    pengumuman = get_object_or_404(Pengumuman,id=id)
    pengumuman.delete()
    return redirect('/dashboard_user/')
