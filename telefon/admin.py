from django.contrib import admin
from .models import Telefon
# Register your models here.

@admin.register(Telefon)
class TelefonAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'brend', 'price', 'stock', 'created_at')
    search_fields = ('name', 'brend')
    list_filter = ('brend', 'created_at')
    ordering = ('-created_at',)
