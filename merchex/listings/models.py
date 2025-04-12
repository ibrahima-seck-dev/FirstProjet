from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

from django.db import models

class Band(models.Model):
    def __str__(self):
        return f'{self.name}' 
    
    class Genre(models.TextChoices):
        HIP_HOP = "HH"
        SYNTH_TOP = "SP"
        ALTERNATIVE_ROCK = "AR"
    name=models.fields.CharField(max_length=100)
    genre = models.fields.CharField(choices=Genre.choices  ,max_length=5 , default=Genre.HIP_HOP)
    biography=models.fields.CharField(max_length=1000 )
    year_formed=models.fields.IntegerField(validators=[MinValueValidator(1900),MaxValueValidator(2025)])
    active=models.fields.BooleanField(default=True)
    official_homepage=models.fields.URLField(null=True , blank=True)
    


class Listing(models.Model):
    class Type(models.TextChoices):
       DISQUE= "RECORD"
       VETEMENTS= "CLOTHING"
       AFFICHE= "POSTERS"
       DIVERS= "MISCELLANEOUS"
    
    title=models.fields.CharField(max_length=100)
    description=models.fields.CharField(max_length=1000)
    sold=models.fields.PositiveIntegerField(default=0)
    year=models.fields.IntegerField(validators=[MaxValueValidator(2025),],null=True)
    type=models.fields.CharField(max_length=200,choices=Type.choices)
    band=models.ForeignKey(Band,null=True,on_delete=models.SET_NULL)