from django.db import models

# Create your models here.

class Tweets(models.Model):
    content = models.CharField(max_length=256)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.content
    
class Pokemon(models.Model):
    nombre = models.CharField(max_length=32)
    tipo = models.CharField(max_length=32)
    energia = models.IntegerField()

    def __str__(self):
        return self.nombre