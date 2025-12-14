from django.contrib import admin
from .models import Komputer
# Register your models here.

@admin.register(Komputer)
class KomputerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'brend', 'price', 'stock', 'ekran_olchami', 'created_at')
    search_fields = ('name', 'brend')
    list_filter = ('brend', 'created_at')
    ordering = ('-created_at',)
