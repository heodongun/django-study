from django.contrib import admin

from .models import Category, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "author", "published_at")
    prepopulated_fields = {"slug": ("title",)}
    list_filter = ("status", "category")
    search_fields = ("title", "content")
