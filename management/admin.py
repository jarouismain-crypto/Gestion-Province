"""Django fournit l'administration ; ces listes indiquent quoi afficher."""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Division, Project, Service, Task, TaskHistory, User

admin.site.site_header = 'Administration Ismo Stage'
admin.site.site_title = 'Ismo Stage'
admin.site.index_title = 'Gestion simple des projets et des tâches'


@admin.register(Division)
class DivisionAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'division')
    list_filter = ('division',)
    search_fields = ('name',)


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (('Organisation provinciale', {'fields': ('role', 'division', 'service')}),)
    add_fieldsets = UserAdmin.add_fieldsets + (('Organisation provinciale', {'fields': ('first_name', 'last_name', 'email', 'role', 'division', 'service')}),)
    list_display = ('username', 'first_name', 'last_name', 'role', 'division', 'service', 'is_active')
    list_filter = ('role', 'division', 'service', 'is_active')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'division', 'manager', 'status', 'deadline')
    list_filter = ('status', 'division')
    search_fields = ('name', 'description')


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'assigned_to', 'priority', 'status', 'deadline')
    list_filter = ('status', 'priority', 'project')
    search_fields = ('title', 'description', 'project__name')


@admin.register(TaskHistory)
class TaskHistoryAdmin(admin.ModelAdmin):
    # L'historique est consultable, sans ajout ou modification depuis l'administration.
    list_display = ('task', 'user', 'action', 'date')
    list_filter = ('date', 'user')
    search_fields = ('task__title', 'user__username', 'action')
    readonly_fields = ('task', 'user', 'action', 'date')

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
