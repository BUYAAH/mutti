from .models import SiteSettings


def site_settings(request):
    """Gør kontaktoplysninger og tekster tilgængelige i alle skabeloner som `site`."""
    return {"site": SiteSettings.load()}
