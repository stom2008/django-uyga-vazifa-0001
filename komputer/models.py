from django.db import models

# Create your models here.

from django.db import models

class Komputer(models.Model):
    name = models.CharField(max_length=100)
    brend = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='komputerlar/')
    desc = models.TextField()
    stock = models.PositiveIntegerField()
    xotira = models.CharField(max_length=50)
    ram = models.CharField(max_length=50)
    ekran_olchami = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name