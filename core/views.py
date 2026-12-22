from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.shortcuts import render, get_object_or_404, redirect
from .models import Tarea
from .forms import TareaForm, RegistroForm

@login_required
def inicio(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            tarea = form.save(commit=False)
            tarea.usuario = request.user
            tarea.save()
            return redirect('inicio')
    else:
        form = TareaForm()

    filtro = request.GET.get('filtro', 'todas')
    tareas = Tarea.objects.filter(usuario=request.user).order_by('-creada')

    if filtro == 'pendientes':
        tareas = tareas.filter(completada=False)
    elif filtro == 'completadas':
        tareas = tareas.filter(completada=True)

    return render(request, 'core/inicio.html', {
        'tareas': tareas,
        'form': form,
        'filtro': filtro
    })

@login_required
def completar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk, usuario=request.user)
    if request.method == 'POST':
        tarea.completada = not tarea.completada
        tarea.save()
    return redirect('inicio')

@login_required
def eliminar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk, usuario=request.user)
    if request.method == 'POST':
        tarea.delete()
    return redirect('inicio')

@login_required
def editar_tarea(request, pk):
    tarea = get_object_or_404(Tarea, pk=pk, usuario=request.user)
    if request.method == 'POST':
        form = TareaForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('inicio')
    else:
        form = TareaForm(instance=tarea)
    return render(request, 'core/editar.html', {'form': form, 'tarea': tarea})

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('inicio')
    else:
        form = RegistroForm()
    return render(request, 'core/registro.html', {'form': form})