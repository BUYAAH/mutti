from django.apps import AppConfig
from django.db.models.signals import post_migrate

# Brugere i denne gruppe ser kun Værker, Kategorier og Indstillinger i admin
ARTIST_GROUP = "Keramiker"


def create_artist_group(sender, **kwargs):
    """Opretter gruppen efter hver migrate, så rettighederne altid passer til modellerne."""
    from django.contrib.auth.management import create_permissions
    from django.contrib.auth.models import Group, Permission

    create_permissions(sender, verbosity=0)

    wanted = [
        "add_item", "change_item", "delete_item", "view_item",
        "add_category", "change_category", "delete_category", "view_category",
        "change_sitesettings", "view_sitesettings",
    ]
    group, _ = Group.objects.get_or_create(name=ARTIST_GROUP)
    group.permissions.set(
        Permission.objects.filter(content_type__app_label="core", codename__in=wanted)
    )


class CoreConfig(AppConfig):
    name = 'core'
    verbose_name = "Hjemmesiden"

    def ready(self):
        post_migrate.connect(create_artist_group, sender=self)
