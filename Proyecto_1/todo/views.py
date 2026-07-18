from django.shortcuts import render , redirect 
from .models import Tarea
from .forms import TareaForm
# Create your views here.
def home(request):
    urgente_importante = Tarea.objects.filter(urgente=True, importante=True)
    urgente_no_importante = Tarea.objects.filter(urgente=True, importante=False)
    no_urgente_importante = Tarea.objects.filter(urgente=False, importante=True)
    no_urgente_no_importante = Tarea.objects.filter(urgente=False, importante=False)

    context = {
        'urgente_importante': urgente_importante,
        'urgente_no_importante': urgente_no_importante,
        'no_urgente_importante': no_urgente_importante,
        'no_urgente_no_importante': no_urgente_no_importante,
    }
    return render(request, 'todo/home.html', context)

def agregar(request):
    if request.method == "POST":
        form = TareaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = TareaForm()
    context = {'form' : form}
    return render(request, 'todo/agregar.html', context)
def eliminar(request, tarea_id):
    tarea = Tarea.objects.get(id=tarea_id)
    tarea.delete()
    return redirect("home")

def editar(request, tarea_id):
    tarea = Tarea.objects.get(id=tarea_id)
    if request.method == "POST":
        form =TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = TareaForm(instance=tarea)
    context = {"form" : form}
    return render(request, "todo/editar.html", context)
