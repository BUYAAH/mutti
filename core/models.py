from io import BytesIO
from pathlib import Path

from django.core.files.base import ContentFile
from django.db import models
from django.utils.text import slugify
from PIL import Image, ImageOps

# Længste side på et uploadet billede. Rigeligt til den store visning,
# men langt under de 3-5 MB en telefon leverer.
MAX_IMAGE_SIDE = 1600


def prepare_upload(field_file):
    """Retter retning, skalerer ned og gemmer et nyuploadet billede som JPEG."""
    field_file.file.seek(0)
    img = Image.open(field_file.file)
    img = ImageOps.exif_transpose(img)

    if img.mode in ("RGBA", "LA", "P"):
        # Gennemsigtige områder bliver hvide i stedet for sorte
        img = img.convert("RGBA")
        background = Image.new("RGB", img.size, "white")
        background.paste(img, mask=img.getchannel("A"))
        img = background
    elif img.mode != "RGB":
        img = img.convert("RGB")

    img.thumbnail((MAX_IMAGE_SIDE, MAX_IMAGE_SIDE), Image.Resampling.LANCZOS)

    buffer = BytesIO()
    img.save(buffer, "JPEG", quality=85, optimize=True)
    name = f"{Path(field_file.name).stem}.jpg"
    field_file.save(name, ContentFile(buffer.getvalue()), save=False)


class Category(models.Model):
    name = models.CharField("Navn", max_length=100, help_text="Fx Fade, Dyr eller Pynt.")
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name = "Kategori"
        verbose_name_plural = "Kategorier"
        ordering = ["name"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Item(models.Model):
    title = models.CharField("Titel", max_length=200, help_text="Navnet på stykket, som det skal stå på siden.")
    price = models.DecimalField(
        "Pris (kr.)",
        max_digits=6,
        decimal_places=0,
        help_text="Skriv prisen i hele kroner, fx 350.",
    )
    image = models.ImageField(
        "Billede",
        upload_to="items/",
        help_text="Vælg et billede fra telefonen eller computeren. Siden tilpasser selv størrelse og retning.",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Kategori",
        related_name="items",
        help_text="Bruges til knapperne, som gæsterne kan sortere efter.",
    )
    is_sold = models.BooleanField(
        "Solgt",
        default=False,
        help_text="Sæt flueben, når stykket er solgt. Det bliver stående på siden med et Solgt-mærke.",
    )
    is_featured = models.BooleanField(
        "Vis på forsiden",
        default=False,
        help_text="Gør dette stykke til det store billede øverst på forsiden. "
                  "Der kan kun være ét ad gangen, så det forrige bliver automatisk fravalgt. "
                  "Er intet valgt, bruges det nyeste stykke.",
    )
    is_hidden = models.BooleanField(
        "Skjul",
        default=False,
        help_text="Sæt flueben for at tage stykket af siden uden at slette det. Fjern fluebenet for at vise det igen.",
    )
    created_at = models.DateTimeField("Oprettet", auto_now_add=True)

    class Meta:
        verbose_name = "Værk"
        verbose_name_plural = "Værker"
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        # _committed er False, når der lige er valgt en ny fil
        if self.image and not self.image._committed:
            prepare_upload(self.image)
        super().save(*args, **kwargs)
        if self.is_featured:
            Item.objects.exclude(pk=self.pk).filter(is_featured=True).update(is_featured=False)

    def __str__(self):
        return self.title


DEFAULT_QUOTE = (
    "Jeg har altid haft mange skøre og sjove tanker. "
    "Med keramikken fandt jeg endelig et redskab, der kunne udtrykke dem."
)

DEFAULT_ABOUT = (
    "Helle har altid haft kort fra idé til handling. Manden Mogens nåede knapt at se sig om, "
    "før stuen var lavet om til keramikstudio med instrumenter, ler og kemi i alle kroge.\n\n"
    "Siden er det hele rykket ud i kolonihaven, hvor Mogens har bygget et atelier og fået den "
    "ærefulde opgave at holde øje med ovnen og dens 1200 °C. Når ovnen hviler, finder man dem "
    "gerne i sydens varme, hvor de næste idéer bliver til."
)


class SiteSettings(models.Model):
    """Oplysninger, som Helle selv kan rette. Der findes altid præcis én række."""

    phone = models.CharField(
        "Telefon",
        max_length=30,
        blank=True,
        help_text="Vises stort under Kontakt, fx 12 34 56 78. Lad feltet stå tomt for at skjule nummeret.",
    )
    email = models.EmailField(
        "Mail",
        default="helle@helleaaen.dk",
        help_text="Den adresse, gæsternes mails bliver sendt til.",
    )
    instagram = models.URLField(
        "Instagram",
        blank=True,
        help_text="Hele adressen, fx https://www.instagram.com/ditnavn. Lad feltet stå tomt for at skjule knappen.",
    )
    location = models.CharField(
        "Linje under kontaktoplysningerne",
        max_length=200,
        blank=True,
        default="Atelieret ligger i kolonihaven. Kig forbi efter aftale.",
    )
    about_quote = models.TextField(
        "Citat",
        default=DEFAULT_QUOTE,
        help_text="Det fremhævede citat under “Hende med leret”. Skriv det uden anførselstegn.",
    )
    about_text = models.TextField(
        "Tekst om Helle",
        default=DEFAULT_ABOUT,
        help_text="Lav en tom linje mellem afsnittene.",
    )

    class Meta:
        verbose_name = "Indstillinger"
        verbose_name_plural = "Indstillinger"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    @property
    def phone_href(self):
        """Nummeret til tel:-links. Otte cifre uden landekode får +45 foran."""
        digits = "".join(c for c in self.phone if c.isdigit() or c == "+")
        if len(digits) == 8 and digits.isdigit():
            return f"+45{digits}"
        return digits

    def __str__(self):
        return "Kontaktoplysninger og tekster"
