from django.shortcuts import render, redirect
from .models import Auto
from .forms import FormularioAuto
# Create your views here.

def lista_de_autos(request):

    if request.method == "POST":
        form = FormularioAuto(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = FormularioAuto()

    autos = Auto.objects.all()

    return render(request, 'autos.html', {
        'form': form,
        'autos': autos
    })