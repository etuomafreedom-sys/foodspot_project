from django.contrib import admin
from .models import Category, DailySpecial, FoodSpot


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(FoodSpot)
class FoodSpotAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price_range', 'location', 'is_open')
    list_filter = ('category', 'price_range', 'is_open')
    search_fields = ('name', 'location')


@admin.register(DailySpecial)
class DailySpecialAdmin(admin.ModelAdmin):
    list_display = ('title', 'spot', 'day', 'price')
    list_filter = ('day',)