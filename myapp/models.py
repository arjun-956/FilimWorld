from django.db import models

# Create your models here.


class FiliWorld(models.Model):

    title=models.CharField(max_length=30)
    year=models.CharField(max_length=30)
    genre=models.CharField(max_length=30)
    directer=models.CharField(max_length=30)
    tags=models.CharField(max_length=30)
    songs=models.PositiveBigIntegerField()
    language=models.CharField(max_length=30)
    is_trending=models.CharField(max_length=30)

    def __str__(self):
        return self.title

class Cast(models.Model):

    cast=models.CharField(max_length=200)
    actor=models.CharField(max_length=200)
    acterss=models.CharField(max_length=200)
    num_actors=models.IntegerField(null=True)
    musician=models.CharField(max_length=200)

    def __str__(self):
        return self.cast
