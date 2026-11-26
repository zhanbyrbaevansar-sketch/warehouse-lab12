from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField()
    min_quantity = models.PositiveIntegerField()

    @property
    def low_stock(self):
        return self.quantity <= self.min_quantity

    def __str__(self):
        return self.name