from django.contrib import admin

from .models import AboutProfile, ContactProfile, Project, ResumeProfile, Skill


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "featured", "updated_at")
    list_filter = ("category", "featured")
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ("title", "summary", "tools_used")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "confidence")
    list_filter = ("category",)
    search_fields = ("name", "evidence")


@admin.register(ContactProfile)
class ContactProfileAdmin(admin.ModelAdmin):
    list_display = ("email", "github_url", "linkedin_url", "updated_at")

    def has_add_permission(self, request):
        return not ContactProfile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ResumeProfile)
class ResumeProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        (None, {"fields": ("name", "hero_title", "summary", "technical_strengths")}),
        ("Resume Lists", {"fields": ("selected_projects",)}),
    )
    list_display = ("name", "updated_at")

    def has_add_permission(self, request):
        return not ResumeProfile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AboutProfile)
class AboutProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Hero", {"fields": ("hero_title",)}),
        ("Story", {"fields": ("story_heading", "story_paragraph_one", "story_paragraph_two")}),
        ("Side Panel", {"fields": ("note_heading", "note_text")}),
    )
    list_display = ("hero_title", "updated_at")

    def has_add_permission(self, request):
        return not AboutProfile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


