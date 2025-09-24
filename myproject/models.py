
# Create your models here.
from django.db import models

class Yangiliklar(models.Model):
    title = models.CharField(max_length=512)
    name = models.CharField(max_length=512)
    familiya = models.CharField()
    rasm = models.ImageField(upload_to='images/')
    phone_number = models.CharField(max_length=120)
    avtobiography = models.CharField(max_length=300)
    birth_date = models.CharField(max_length=300)
    def __str__(self):
        return self.title
