from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Plant
from .serializers import PlantSerializer


def home(request):
    return render(request, 'plants/home.html')


def about(request):
    return HttpResponse("This is Plant Management System")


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


@api_view(['GET'])
def plant_api(request):
    plants = Plant.objects.all()

    serializer = PlantSerializer(plants, many=True)

    return Response(serializer.data)