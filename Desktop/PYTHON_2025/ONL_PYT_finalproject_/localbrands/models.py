from django.db import models
from django.conf import settings
from django.contrib.auth.models import User

class Gender(models.Model):
    """Who is local fashion brand targeting - women, men, children."""
    name = models.CharField(max_length=100, choices= [
        ("women", "Women"),
        ("men", "Men"),
        ("children", "Children"),
    ], unique=True)

    def __str__(self):
        return self.name

class Fabric(models.Model):
    """Fabric types that the local brand mainly uses."""
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class LocalBrands(models.Model):
    """Local brands listed in the platform."""
    name = models.CharField(max_length=100)
    description = models.TextField()
    website = models.URLField()
    gender = models.ManyToManyField('Gender', blank=True)
    fabric = models.ManyToManyField('Fabric', blank=True)
    category = models.ManyToManyField('Category', blank=True)
    origin = models.ForeignKey('Origin', on_delete=models.SET_NULL, null=True,blank=True,related_name="brands")
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name

class Category(models.Model):
    """Category of products offered by the local brand."""
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Origin (models.Model):
    """Location of the brand - city, state."""
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.city} {self.state}"


