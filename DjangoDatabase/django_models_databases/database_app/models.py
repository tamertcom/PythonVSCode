from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Musician(models.Model):
    name = models.CharField(max_length=100)
    instrument = models.CharField(max_length=100)
    age = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(120)])
    salary = models.IntegerField(default=0, validators=[MinValueValidator(0)])

    def __str__(self):
        return f" Name: {self.name}, Instrument: {self.instrument}, Age: {self.age}, Salary: {self.salary}"
        
    