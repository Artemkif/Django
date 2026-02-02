from django.db import models
from django.utils.text import slugify

class Phone(models.Model):
    # Поля из CSV файла
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    image = models.URLField(max_length=500)
    price = models.IntegerField()
    release_date = models.DateField()
    lte_exists = models.BooleanField(default=False)
    slug = models.SlugField(max_length=100, unique=True)

    def save(self, *args, **kwargs):
        # Автоматически создаем slug из названия
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name