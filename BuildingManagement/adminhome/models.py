import django
from django.db import models

# Create your models here.

class Country_model(models.Model):
    Country = models.CharField(max_length=30)

    def __str__(self):
        return self.Country

class State_model(models.Model):
    State = models.CharField(max_length=30)
    Country = models.ForeignKey(Country_model, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.State

class City_model(models.Model):
    City = models.CharField(max_length=30)
    State = models.ForeignKey(State_model, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.City

class Area_model(models.Model):
    Area = models.CharField(max_length=30)
    City = models.ForeignKey(City_model, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.Area

class Buildingtype_model(models.Model):
    Buildingtype = models.CharField(max_length=30)
    Description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.Buildingtype

class Service_model(models.Model):
    Servicetype = models.CharField(max_length=30)

    def __str__(self):
        return self.Servicetype

class Facility_model(models.Model):
    Facility = models.CharField(max_length=30)

    def __str__(self):
        return self.Facility



