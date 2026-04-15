from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100)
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
    title = models.CharField("Titel", max_length=200)
    price = models.DecimalField("Pris (DKK)", max_digits=8, decimal_places=2)
    image = models.ImageField("Billede", upload_to="items/")
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Kategori",
        related_name="items",
    )
    is_sold = models.BooleanField("Solgt", default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Keramik-item"
        verbose_name_plural = "Keramik-items"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
