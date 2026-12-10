from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.http import HttpResponse
from .models import Plant
from .forms import PlantForm


def about(request):
    return HttpResponse("Plant Management System")


def plant_list(request):
    plants = Plant.objects.all()
    return render(request, 'plants/plant_list.html', {
        'plants': plants
    })


def plant_detail(request, plant_id):
    plant = get_object_or_404(Plant, id=plant_id)
    return render(request, 'plants/plant_detail.html', {
        'plant': plant
    })


def add_plant(request):
    form = PlantForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('plant_list')

    return render(request, 'plants/plant_form.html', {
        'form': form
    })


def update_plant(request, plant_id):
    plant = get_object_or_404(Plant, id=plant_id)
    form = PlantForm(request.POST or None, instance=plant)

    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('plant_list')

    return render(request, 'plants/plant_form.html', {
        'form': form,
        'plant': plant
    })


@require_POST
def delete_plant(request, plant_id):
    plant = get_object_or_404(Plant, id=plant_id)
    plant.delete()
    return redirect('plant_list')