from django.contrib import admin
from .models import Movie


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'release_date', 'duration_minutes', 'is_active']
    search_fields = ['title']
    list_filter = ['is_active']