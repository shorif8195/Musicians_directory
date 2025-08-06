from django.db import models

# Create your models here.
class Musician(models.Model):
    firstName = models.CharField(max_length=20)
    lastName = models.CharField(max_length=20)
    email = models.EmailField()
    phoneNumber = models.CharField(max_length=11)
    instrumentType = models.CharField()

    def __str__(self):
        return self.firstName
