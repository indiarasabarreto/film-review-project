from django.contrib import admin
from .models import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'author', 'rating', 'published_at')
    list_filter = ('status', 'rating')
    search_fields = ('title', 'body')