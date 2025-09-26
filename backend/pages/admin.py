from django.contrib import admin
from .models import Workspace, Page

@admin.register(Workspace)
class WorkspaceAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'created_at')  # 'created_at' now exists in the model
    search_fields = ('name', 'owner__username')

@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title', 'workspace', 'created_at')
    search_fields = ('title', 'workspace__name')
