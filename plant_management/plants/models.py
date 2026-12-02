from django.db import models


class Plant(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.IntegerField()

    def __str__(self):
        return self.name