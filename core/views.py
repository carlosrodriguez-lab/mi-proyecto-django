from datetime import date
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import RegistroForm, TareaForm
from .models import Tarea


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
    q = request.GET.get('q', '').strip()
    orden = request.GET.get('orden', '-creada')

    ordenes_validos = {
        '-creada',
        'creada',
        'prioridad',
        'fecha_limite',
        'titulo',
    }
    if orden not in ordenes_validos:
        orden = '-creada'

    base_qs = Tarea.objects.filter(usuario=request.user)
    tareas = base_qs.order_by(orden)

    if q:
        tareas = tareas.filter(Q(titulo__icontains=q))

    if filtro == 'pendientes':
        tareas = tareas.filter(completada=False)
    elif filtro == 'completadas':
        tareas = tareas.filter(completada=True)
    elif filtro == 'vencidas':
        tareas = tareas.filter(completada=False, fecha_limite__lt=date.today())

    total = base_qs.count()
    pendientes = base_qs.filter(completada=False).count()
    completadas = base_qs.filter(completada=True).count()
    vencidas = base_qs.filter(
        completada=False,
        fecha_limite__lt=date.today()
    ).count()

    return render(request, 'core/inicio.html', {
        'tareas': tareas,
        'form': form,
        'filtro': filtro,
        'q': q,
        'orden': orden,
        'stats': {
            'total': total,
            'pendientes': pendientes,
            'completadas': completadas,
            'vencidas': vencidas,
        }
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