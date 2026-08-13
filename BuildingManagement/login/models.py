from django.contrib.auth.models import User
from django.db import models
import django

from adminhome.models import State_model, City_model, Area_model


# Create your models here.


class Role_Model(models.Model):
    user_type=models.CharField(max_length=20)
    Login=models.OneToOneField(User,on_delete=models.CASCADE)

gender_choices = [
    ('Male', 'Male'),
    ('Female', 'Female'),
    ('Other', 'Other'),
]

class Buildermodel(models.Model):
    Login = models.ForeignKey(User, on_delete=models.CASCADE,null=True)
    FirstName = models.CharField(max_length=100)
    LastName = models.CharField(max_length=100)
    Address = models.TextField()
    State = models.ForeignKey(State_model, on_delete=models.CASCADE, null=True)
    City = models.ForeignKey(City_model, on_delete=models.CASCADE, null=True)
    Area = models.CharField(max_length=100, null=True)

    Gender = models.CharField(max_length=10, choices=gender_choices)
    Website = models.CharField(max_length=300, null=True, blank=True)
    MobileNumber = models.CharField(max_length=15)
    Email = models.EmailField()

    CreatedAt = models.DateTimeField(auto_now_add=True)
    UpdatedAt = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.FirstName} {self.LastName}"


class Clientmodel(models.Model):
    Login = models.ForeignKey(User, on_delete=models.CASCADE,null=True)
    FirstName = models.CharField(max_length=60)
    LastName = models.CharField(max_length=60)
    Address = models.TextField()


    Gender = models.CharField(max_length=10,choices=gender_choices,null=True )

    State = models.ForeignKey(State_model, on_delete=models.CASCADE, null=True)
    City = models.ForeignKey(City_model, on_delete=models.CASCADE, null=True)
    Area = models.CharField(max_length=100, null=True)

    MobileNumber = models.CharField(max_length=15)
    Email = models.EmailField()
    Status = models.CharField(max_length=15,default='New')

    CreatedAt = models.DateTimeField(auto_now_add=True)
    UpdatedAt = models.DateTimeField(auto_now=True)


    def __str__(self):
        return f"{self.FirstName} {self.LastName}"



