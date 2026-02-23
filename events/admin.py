
from django.contrib import admin
from .models import Event, Participant, Category, EventImage

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('name', 'date', 'location', 'Category')
    list_filter = ('Category', 'date')

admin.site.register(Participant)
admin.site.register(EventImage)