from django.urls import path
from . import views

urlpatterns = [
    path('', views.plant_list, name='home'),
    path('about/', views.about, name='about'),
    path('plants/', views.plant_list, name='plant_list'),

    path('plants/<int:plant_id>/', views.plant_detail,
         name='plant_detail'),

    path('plants/add/', views.add_plant, name='add_plant'),

    path('plants/<int:plant_id>/update/', views.update_plant,
         name='update_plant'),

    path('plants/<int:plant_id>/delete/', views.delete_plant,
         name='delete_plant'),
]