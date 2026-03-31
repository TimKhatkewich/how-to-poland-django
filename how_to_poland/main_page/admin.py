from django.contrib import admin
from .models import Category, Initiative

admin.site.register(Category)

@admin.register(Initiative)
class InitiativeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'is_approved', 'is_featured', 'created_at')
    list_editable = ('is_approved', 'is_featured')
    list_filter = ('is_approved', 'category', 'is_featured')
    search_fields = ('title', 'city')
