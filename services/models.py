from django.db import models
from django.urls import reverse


class Service(models.Model):
    class Category(models.TextChoices):
        ACCOUNTING = "accounting", "Accounting & Bookkeeping"
        INVESTMENT = "investment", "Investment Advisory"
        SECRETARIAL = "secretarial", "Corporate Secretarial"

    title = models.CharField(max_length=120)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=20, choices=Category.choices)
    summary = models.CharField(max_length=240)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="bi-graph-up-arrow")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "title"]
        verbose_name_plural = "services"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("services:detail", kwargs={"slug": self.slug})
