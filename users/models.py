from django.db import models

# Create your models here.

class Customer(models.Model):
    tg_id = models.BigIntegerField(unique=True)
    ism = models.CharField(max_length=50)
    familiya = models.CharField(max_length=50)
    yosh = models.PositiveSmallIntegerField(blank=True, null=True)
    jins = models.CharField(max_length=20, blank=True, null=True)
    raqam = models.CharField(max_length=20, blank=True, null=True)   #
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.ism