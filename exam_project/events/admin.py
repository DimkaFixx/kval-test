from django.contrib import admin
from .models import Event

@admin.register(Event)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'location', 'event_date', 'max_guests', 'created_at')
    list_filter = ('title',)
    search_fields = ('title', 'location')