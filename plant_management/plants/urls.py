from django.urls import path
from . import views

app_name = 'plants'

urlpatterns = [
    path('', views.home, name='home'),

    path('about/', views.about, name='about'),

    path('plants/', views.plant_list, name='plant_list'),

    path('plants/<int:plant_id>/', views.plant_detail, name='plant_detail'),

    path('api/plants/', views.plant_api, name='plant_api'),
]