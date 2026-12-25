from django.contrib import admin

from .models import Profile, Project

admin.site.site_header = "Junaiden Alon — Portfolio Admin"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage Profile & Completed Works"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "role", "email", "availability")

    def has_add_permission(self, request):
        # Iisang profile lang: kapag may record na, hindi na pwede mag-add ng bago.
        return not Profile.objects.exists()


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "year", "category", "featured", "updated_at")
    list_filter = ("year", "category", "featured")
    search_fields = ("title", "summary", "tech", "details")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("featured",)
    fieldsets = (
        ("Basic Info", {"fields": ("title", "slug", "summary", "details")}),
        ("Timeline & Type", {"fields": ("year", "category", "role", "featured")}),
        ("Tech & Links", {"fields": ("tech", "live_url", "repo_url", "image_url")}),
    )
