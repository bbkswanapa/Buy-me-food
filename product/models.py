from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=50)
    price = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='product', null=True, blank=True)
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.name
