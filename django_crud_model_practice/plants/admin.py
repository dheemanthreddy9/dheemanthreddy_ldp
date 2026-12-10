from django.contrib import admin
from .models import Plant, Category


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price', 'quantity')
    search_fields = ('name', 'category__name')
    list_filter = ('category',)


admin.site.register(Category)