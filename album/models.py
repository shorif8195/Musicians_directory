from django.db import models
from musician.models import Musician
# Create your models here.
class Album(models.Model):
        

        album_name = models.CharField(max_length=100)
        album_date = models.DateTimeField()
        rating = models.CharField( max_length=1 )
        musicianName= models.ForeignKey(Musician,on_delete=models.CASCADE)

        def __str__(self):
                return self.album_name
