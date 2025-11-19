from django.contrib import admin

from .models import Enrollment, Lesson, LessonProgress, Workshop


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1


@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    list_display = ("title", "difficulty", "start_date", "is_active")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [LessonInline]


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("user", "workshop", "progress", "enrolled_at")
    list_filter = ("workshop",)


@admin.register(LessonProgress)
class LessonProgressAdmin(admin.ModelAdmin):
    list_display = ("enrollment", "lesson", "is_completed", "completed_at")
