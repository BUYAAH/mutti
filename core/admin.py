from django.contrib import admin
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.utils.html import format_html

from .models import Category, Item, SiteSettings

admin.site.site_header = "Helle Aaen Keramik"
admin.site.site_title = "Helle Aaen Keramik"
admin.site.index_title = "Her styrer du din hjemmeside"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "antal"]
    # Slug'en laves automatisk ud fra navnet, så den behøver Helle ikke se
    fields = ["name"]

    @admin.display(description="Antal værker")
    def antal(self, obj):
        return obj.items.count()


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ["miniature", "title", "category", "price", "is_sold", "is_hidden", "is_featured"]
    list_display_links = ["miniature", "title"]
    list_editable = ["category", "price", "is_sold", "is_hidden"]
    list_filter = ["category", "is_sold", "is_hidden"]
    search_fields = ["title"]
    readonly_fields = ["forhaandsvisning"]
    actions = ["marker_solgt", "marker_ikke_solgt"]
    fieldsets = [
        (None, {"fields": ["title", "image", "forhaandsvisning", "price", "category"]}),
        ("Status", {"fields": ["is_sold", "is_featured", "is_hidden"]}),
    ]

    @admin.display(description="Billede")
    def miniature(self, obj):
        if not obj.image:
            return "—"
        return format_html(
            '<img src="{}" alt="" style="width:64px;height:64px;object-fit:cover;border-radius:8px;">',
            obj.image.url,
        )

    @admin.display(description="Nuværende billede")
    def forhaandsvisning(self, obj):
        if not obj.pk or not obj.image:
            return "Billedet vises her, når værket er gemt."
        return format_html(
            '<img src="{}" alt="" style="max-width:320px;max-height:320px;border-radius:12px;">',
            obj.image.url,
        )

    @admin.action(description="Markér valgte som solgt")
    def marker_solgt(self, request, queryset):
        antal = queryset.update(is_sold=True)
        self.message_user(request, f"{antal} værk(er) er markeret som solgt.")

    @admin.action(description="Markér valgte som ikke solgt")
    def marker_ikke_solgt(self, request, queryset):
        antal = queryset.update(is_sold=False)
        self.message_user(request, f"{antal} værk(er) er markeret som ikke solgt.")


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = [
        ("Kontakt", {"fields": ["phone", "email", "instagram", "location"]}),
        ("Om Helle", {"fields": ["about_quote", "about_text"]}),
    ]

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        # Der er kun ét sæt indstillinger, så listen springes over
        obj = SiteSettings.load()
        return HttpResponseRedirect(reverse("admin:core_sitesettings_change", args=[obj.pk]))
