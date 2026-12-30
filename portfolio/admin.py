from django.contrib import admin
from .models import ContactMessage, Profile, Project, Skill, TimelineItem


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'role_title', 'education', 'is_available')


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'proficiency', 'order')
    list_filter = ('category',)
    list_editable = ('order', 'proficiency')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'impact_metric', 'featured', 'order')
    list_filter = ('category', 'featured')
    list_editable = ('featured', 'order')
    prepopulated_fields = {'slug': ('title',)}


@admin.register(TimelineItem)
class TimelineItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'item_type', 'organization', 'period', 'order')
    list_filter = ('item_type',)
    list_editable = ('order',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at', 'is_read')
    list_filter = ('is_read', 'created_at')
    list_editable = ('is_read',)
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')
