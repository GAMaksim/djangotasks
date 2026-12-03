from django.contrib import admin
from .models import Specialty, Trainer, Member, Session


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialty', 'experience')
    list_filter = ('specialty',)
    search_fields = ('name',)


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'membership_type', 'trainer', 'joined_at')
    list_filter = ('membership_type', 'trainer')
    search_fields = ('name', 'phone', 'email')


@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ('title', 'trainer', 'date', 'time', 'duration_minutes')
    list_filter = ('trainer', 'date')
    search_fields = ('title',)
